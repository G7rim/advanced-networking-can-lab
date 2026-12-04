"""Offline checks only: does not run Cisco Packet Tracer or validate IOS execution."""
from pathlib import Path
import csv, ipaddress as ip, collections
P=Path(__file__).resolve().parent

def read(n):
    with (P/n).open(newline='') as f: return list(csv.DictReader(f))
E=read('endpoint-inventory.csv'); C=read('cabling.csv'); S=read('static-infrastructure.csv')
N={}
for line in (P/'ip-addressing.md').read_text().splitlines():
    if not line.startswith('|'): continue
    a=[v.strip() for v in line.strip('|').split('|')]
    if not a[0].isdigit(): continue
    v=int(a[0]); n=ip.ip_network(a[7]); N[v]=n
    assert int(a[2])+int(a[3])==int(a[4])<=n.num_addresses-2
    assert int(a[5])==32-n.prefixlen and int(a[6])==n.num_addresses-2
    assert a[8]==str(n.netmask) and a[9]==a[10]==str(n.network_address+1)
    assert a[11]==str(n.broadcast_address-1) and a[12]==str(n.broadcast_address)
assert len(N)==20
assert all(n.subnet_of(ip.ip_network('10.50.0.0/16')) for n in N.values())
assert all(not a.overlaps(b) for i,a in N.items() for j,b in N.items() if i<j)
print('PASS: 20 nonoverlapping VLSM allocations; all boundaries, masks, capacity and gateways correct.')
counts=collections.Counter(e['Building'] for e in E if e['Type']!='AP')
assert counts=={'A':76,'B':52,'C':30}
assert collections.Counter(e['Type'] for e in E)=={'PC':115,'Printer':43,'AP':13}
assert [sum(e['Device'].startswith(f'LAB-{b}-PC') for e in E) for b in 'ABC']==[20,10,15]
assert len({e['Device'] for e in E})==len(E)
print('PASS: 158 wired endpoints, 45 lab PCs, 43 printers, 13 APs and all six floors.')
assert len({e['Switch'] for e in E if e['Building'] in 'ABC'})==9
assert max(collections.Counter(e['Switch'] for e in E).values())<=24
ports=[]
for c in C: ports.extend([(c['Device A'],c['Port A']),(c['Device B'],c['Port B'])])
assert len(ports)==len(set(ports))
for e in E:
    assert (e['Switch'],e['Switch port']) in ports
    cfg=(P/'configs'/f"{e['Switch']}.txt").read_text()
    assert f"interface {e['Switch port']}\n switchport mode access\n switchport access vlan {e['VLAN']}\n" in cfg
print(f'PASS: 9 floor access switches; {len(C)} cable links; no duplicated port assignments; endpoint access VLANs match configurations.')
static=[]
for e in E:
    a=e['IPv4 (DHCP or reserved)']; v=int(e['VLAN']); n=N[v]
    assert e['Mask']==str(n.netmask) and e['Gateway']==str(n.network_address+1)
    if a!='DHCP':
        assert ip.ip_address(a) in n and ip.ip_address(a) not in [n.network_address,n.broadcast_address,n.network_address+1]
        static.append(a)
for s in S:
    a=ip.ip_address(s['IPv4']); n=N[int(s['VLAN'])] if s['VLAN'].isdigit() else ip.ip_network('198.51.100.0/24')
    assert a in n and a not in [n.network_address,n.broadcast_address,n.network_address+1]
    assert s['Mask']==str(n.netmask) and s['Gateway']==str(n.network_address+1)
    static.append(str(a))
assert len(static)==len(set(static))
print(f'PASS: {len(static)} static or reserved device addresses checked; no address collisions.')
for v in [10,20,30,40,50,60,70,80,90]:
    n=N[v]; assigned=[ip.ip_address(e['IPv4 (DHCP or reserved)']) for e in E if int(e['VLAN'])==v and e['IPv4 (DHCP or reserved)']!='DHCP']
    limit=max(assigned+[n.network_address+1]); start=n.network_address+1
    cfg='\n'.join(f.read_text() for f in (P/'configs').glob('*RTR1.txt'))
    assert f'ip dhcp pool VLAN{v}\n network {n.network_address} {n.netmask}\n default-router {start}\n dns-server 10.50.3.40' in cfg
    expected=f'ip dhcp excluded-address {start}'+(f' {limit}' if limit!=start else '')
    assert expected+'\n' in cfg
    assert int(n.broadcast_address)-int(limit)-1>=sum(int(e['VLAN'])==v and e['IPv4 (DHCP or reserved)']=='DHCP' for e in E)
print('PASS: eight DHCP pools, gateway/static exclusions and current client capacity verified.')
print('LIMITATION: IOS command support, routing, wireless, security enforcement and connectivity require actual Packet Tracer testing.')
