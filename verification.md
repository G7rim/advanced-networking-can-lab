# Network verification

**Status:** Final-file tests for `Campus_CAN_PT821.pkt` are pending. Four screenshots from a separate earlier manual build demonstrate development progress, as recorded below. They do not establish that the supplied project works. Offline VLSM/inventory checks are separate in design-validation.txt and cannot substitute for network testing. Replace pending entries with actual observations and link authentic screenshots in `evidence/`.

Before testing, confirm links, VLANs, IP addresses, DHCP bindings and OSPF neighbors. Record the actual DHCP address of each workstation used; the names below refer to `endpoint-inventory.csv`. For expected-denied tests, confirm the source and destination independently work with permitted peers first, so failure proves policy rather than broken cabling.

| # | Required test | Source and action | Expected result | Actual observation/status | Screenshot to add |
|---:|---|---|---|---|---|
| 1 | Department to local gateway | LAB-A-PC01: `ping 10.50.2.1` | Reply | Pending | `evidence/01-local-gateway.png` |
| 2 | Department to another building | LAB-A-PC01: ping LAB-C-PC01's actual DHCP address | Reply via OSPF | Pending | `evidence/02-interbuilding.png` |
| 3 | Department to campus server | LAB-A-PC01: `ping 10.50.3.34`; browse `http://10.50.3.34` | Ping and application page | Pending | `evidence/03-campus-server.png` |
| 4 | Wi-Fi to gateway | WIFI-A-F1: `ping 10.50.0.1`; repeat all seven laptops | Reply | Pending | `evidence/04-wifi-gateway.png` |
| 5 | Wi-Fi to campus server | WIFI-B-F2: `ping 10.50.3.34` | Reply | Pending | `evidence/05-wifi-server.png` |
| 6 | Wi-Fi to Internet | WIFI-OUTDOOR: `ping 198.51.100.10`; browse `http://198.51.100.10` | Reply and external page | Pending | `evidence/06-wifi-internet.png` |
| 7 | Administration to server | A-F1-OFF07-PC: `ping 10.50.3.36` | Reply | Pending | `evidence/07-admin-server.png` |
| 8 | Authorized IT to infrastructure | A-F1-OFF09-PC (static 10.50.3.98): `ping 10.50.3.114`; if SSH configured, `ssh -l netadmin 10.50.3.114` | Reply; authorized SSH login | Pending | `evidence/08-it-management.png` |
| 9 | Internal to Internet | LAB-C-PC01: `ping 198.51.100.10`; browse `http://198.51.100.10` | Reply and page; PAT entry | Pending | `evidence/09-pat.png` |
| 10 | External host to public DMZ | EXT-HOST1 browser: `http://203.0.113.10` | Campus public HTML page (TCP/80 mapped) | Pending | `evidence/10-public-dmz.png` |
| 11 | External host to internal workstation | EXT-HOST1: ping LAB-A-PC01's actual private IP; inspect FW `show access-lists` | Denied; private route reaches firewall but outside ACL blocks | Pending | `evidence/11-external-block.png` |
| 12 | Sandbox to prohibited admin resource | A-F2-OFF09-PC: ping actual A-F1-OFF07-PC IP; then ping own gateway 10.50.3.81 | Admin access denied; own gateway replies | Pending | `evidence/12-sandbox-block.png` |
| 13 | Inter-building routing | CORE-RTR1: `show ip ospf neighbor`, `show ip route`; Building B router: `show ip route`; traceroute from A to B if supported | Three core adjacencies; remote networks and default route present | Pending | `evidence/13-ospf.png` |
| 14 | DHCP | LAB-A-PC01 and WIFI-C-F2: Desktop IP Configuration > DHCP; routers `show ip dhcp binding` | Valid leases with correct subnet, gateway and DNS; no static conflict | Pending | `evidence/14-dhcp.png` |
| 15 | DNS | LAB-A-PC01: `ping app.campus.example` or browse `http://app.campus.example` | Resolves to 10.50.3.34 and responds | Pending | `evidence/15-dns.png` |

## Additional security and wireless checks

- Ordinary department workstation: ping/SSH the distribution switch management IP 10.50.3.114. Expected deny by user VLAN ACL. Authorized IT should be able to reach it. Record actual observations and ACL counters.
- Sandbox: browse `http://198.51.100.10`; expected outbound HTTP permitted. This confirms the sandbox is functional despite being blocked from administration.
- EXT-HOST1: test an unsolicited connection to a nonpublished port or to the private DMZ proxy; expected deny. Record actual results, not just a red simulation icon.
- On CAMPUS-FW1: `show ip nat translations` after a successful external browser test and internal outbound test; `show access-lists` after denied tests. Capture outputs. If Packet Tracer reports a zero counter or does not support an output, note that and include Simulation Mode PDU details where available.
- Verify Wi-Fi association, DHCP and gateway in all six floors and outdoor common area. Capture representative association screen and all seven client IPs. If the simulator does not realistically model RF handoff, record that limitation instead of claiming seamless roaming.
- Capture full labeled topology, a close-up of each building, the server room, and DMZ/Internet area.

## Troubleshooting order

1. Physical links and port numbers; interfaces up, wait for STP.
2. Correct access VLAN, trunk allowed VLAN list, router encapsulation and IP address.
3. Correct DHCP pool, exclusion, client mask, gateway and DNS.
4. OSPF adjacencies and route table; default route from core and return summary at firewall.
5. NAT translation and inbound/DMZ ACL counters; confirm web service is enabled.
6. AP SSID/security, module, association and VLAN 90 trunk path.

## Final verification statement

Pending actual test completion on the supplied file. Record the Packet Tracer version, testing date, device/model substitutions, unsupported commands, successful tests, intentional denials and any unresolved issues. Only report completion after saving, reopening and retesting the real `.pkt` file.

## Earlier manual-build observations (not final-file evidence)

| Test | Observed result in earlier build | Evidence |
|---|---|---|
| Core OSPF neighbors | Three neighbors (2.2.2.2, 3.3.3.3, 4.4.4.4) in FULL/DR state | [Screenshot](evidence/earlier-manual-build/01-OSPF-neighbors.png) |
| Backbone pings | 10.50.3.194, 10.50.3.198, 10.50.3.202: 5/5 replies each | [Screenshot](evidence/earlier-manual-build/02-Backbone-ping-success.png) |
| PC DHCP | LAB-A-PC01 obtained 10.50.2.8/26, gateway 10.50.2.1, DNS 10.50.3.40 | [Screenshot](evidence/earlier-manual-build/03-DHCP-success.png) |
| PC gateway reachability | 10.50.2.1, 10.50.2.129 and 10.50.2.225: 4/4 replies each | [Screenshot](evidence/earlier-manual-build/04-PC-gateway-connectivity.png) |

These gateway tests are not a substitute for a ping to an actual workstation in another building. Repeat the tests against the final supplied simulation.
