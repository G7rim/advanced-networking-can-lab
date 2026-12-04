# Packet Tracer implementation guide

The following is a construction procedure, not evidence that the simulation has run. Use the exact device names and port schedules in the CSV files. Confirm that your Packet Tracer version accepts each command. Configuration snippets are for fresh devices; enter CLI, decline initial setup prompts, and paste one file per matching device. If a paste fails, enter the rejected line individually and check `?` for version-specific syntax.

## 1. Create and label the physical campus

1. Create a blank Packet Tracer file. Make labeled boxes for Buildings A, B, C; separate Floor 1 and Floor 2 in each box. Add each floor's switch closet. Add server room and core/edge in Building A, a common area, a separate DMZ, and simulated Internet. The topology diagram shows the layout. Label the two inter-building backbone links as planned fiber; the 2960-24TT simulated copper Gigabit ports are a functional fallback. Use a fiber-compatible switch/port pair if available and update `cabling.csv` accordingly.
2. Place six 2911 routers: BLDGA-RTR1, BLDGB-RTR1, BLDGC-RTR1, CORE-RTR1, CAMPUS-FW1, ISP-RTR1. Place 16 2960-24TT switches: nine floor access, three distribution, CORE-SW1, SERVER-SW1, DMZ-SW1 and INTERNET-SW1. Use the exact names in `configs/`.
3. Place all 115 wired PCs and 43 printers, including 20 LAB-A PCs, 10 LAB-B PCs and 15 LAB-C PCs. Use the 158 rows of wired devices in `endpoint-inventory.csv`; do not replace lab PCs with one symbol. Place each office's PC and printer together. Add 13 AP-PT devices listed in the inventory and seven Laptop-PT devices, one per floor and one outside (WIFI-A-F1, WIFI-A-F2, WIFI-B-F1, WIFI-B-F2, WIFI-C-F1, WIFI-C-F2, WIFI-OUTDOOR).
4. Place Server-PT devices for APP-SRV1, APP-SRV2, FILE-SRV1, BACKUP-SRV1, PRINT-SRV1, NAS1, DNS-SRV1, IDS-IPS1, WEB-DMZ1, PROXY-DMZ1 and EXT-SRV1. Use PC-PT or Server-PT for KMS1 and label it KMS administrative console. Add a labeled UPS symbol or standalone closest-equivalent device in the server room (no data port required). Place EXT-HOST1 (PC-PT) on the Internet switch. Label CAMPUS-FW1 as dedicated three-zone hardware router/firewall. Label IDS-IPS1 as sensor representation, not a real signature engine.
5. Connect all ports using `cabling.csv`. Use Auto cable if straight-through/crossover differs for a device. Verify green links and wait for STP convergence. Do not create any extra campus links that could introduce loops.

## 2. Switches and routers

1. Apply the matching text configuration to each floor switch, then all distribution switches, CORE-SW1, SERVER-SW1, DMZ-SW1 and INTERNET-SW1. Verify `show vlan brief` and `show interfaces trunk`; router-facing links are trunks, DMZ/firewall link is an access link. The core-to-building trunks carry only the specific transit VLAN and shared Wi-Fi VLAN. Verify switch management addresses and gateways.
2. Apply CORE-RTR1 and the three BLDG*-RTR1 configurations. Use `show ip interface brief` to confirm that router subinterfaces are up/up. Confirm three OSPF neighbors on core and one neighbor on each building router using `show ip ospf neighbor`; routes should appear with `show ip route`. VLAN 90 exists on building switches but its sole gateway and DHCP server is CORE-RTR1. The core has a specific DMZ route and a high-distance discard summary to avoid loops for unallocated campus ranges. If the simulator rejects the discard Null0 route, leave it out for testing allocated addresses and document the limitation; if it rejects OSPF passive-interface syntax, use explicit passive-interface statements for non-transit subinterfaces instead.
3. Apply ISP-RTR1 and CAMPUS-FW1 configs. Firewall Gi0/0 is inside, Gi0/1 outside, Gi0/2 DMZ. The ISP has a /32 route for public Web IP and a lab-only private route to allow an explicit negative security test at the firewall. Remove the lab-only private route in a production design. Do not publish other ports. If named NAT ACLs are rejected by your version, replace with `access-list 1 permit 10.50.0.0 0.0.255.255` and `ip nat inside source list 1 interface GigabitEthernet0/1 overload` (remove old NAT command first). If any ACL or static NAT command is unsupported, document the exact limitation and test a supported alternative; do not simply remove a security control and claim it works.
4. On managed switches and routers with VTY ACL, configure SSH locally. Example CLI (replace placeholder with a unique local lab secret; never paste the secret into a repository file):

```text
configure terminal
ip domain-name campus.example
username netadmin privilege 15 secret <YOUR_LOCAL_SECRET>
crypto key generate rsa
```

Choose 2048 bits if supported; otherwise use the strongest supported size (often 1024 in Packet Tracer). Then `ip ssh version 2`, `end`, `write memory`. Existing VTY commands permit only IT Operations VLAN 81. Do not enable Telnet as a shortcut. If SSH is unsupported, leave remote access disabled and document the limitation. Do not export running configurations containing credentials; redact authentication material from committed excerpts. Use Packet Tracer console locally for setup. Set a local enable secret if desired, without storing it in Git.

## 3. Wired clients and static devices

- On normal PCs choose Desktop > IP Configuration > DHCP. On printers enter the static IPv4, subnet mask and gateway from `endpoint-inventory.csv`. On the authorized IT workstation A-F1-OFF09-PC use its assigned static IPv4 and DNS `10.50.3.40`. Set static addresses on all server room and Internet devices from `static-infrastructure.csv`. For internal hosts use DNS `10.50.3.40`; the external host can use literal IPs and does not require DNS. On DHCP PCs confirm the gateway and DNS are assigned correctly. Avoid enabling a second DHCP server anywhere.
- On APP-SRV1 and APP-SRV2, turn HTTP on in Services > HTTP and customize index.html with a campus application test page.
- On FILE-SRV1 and BACKUP-SRV1, turn FTP on if supported and create a local lab-only account; do not commit the password. Label backup as a separate server; actual automated backup is not modeled. NAS and print server are representations; use ping for reachability and do not claim unsupported NAS/print functions.
- On DNS-SRV1, Services > DNS > On, add A records `app.campus.example` = 10.50.3.34, `app2.campus.example` = 10.50.3.35, `file.campus.example` = 10.50.3.36, `print.campus.example` = 10.50.3.38. Internal clients should use DNS-SRV1. DNS forwarding to the Internet is not implemented.
- On WEB-DMZ1, enable HTTP (disable HTTPS unless separately configured), replace index.html with the provided `public-index.html`. On PROXY-DMZ1, label as proxy and keep unnecessary services off. The native proxy application is not simulated. External publication is HTTP-only. On EXT-SRV1 enable HTTP and use a distinct page reading `Simulated ISP HTTP service`.
- On IDS-IPS1 keep unnecessary server services off. For versions that support SPAN, use the following on SERVER-SW1: `monitor session 1 source interface Gi0/1 both` and `monitor session 1 destination interface Fa0/8` in global config mode. Mirroring the server uplink allows observation of traffic to/from the central server room. In SPAN mode the sensor port becomes receive-only; do not expect its assigned management IP to respond on that port. If SPAN is unavailable, retain the labeled sensor on VLAN 100 and explain the logical placement; no live detection claims. Do not put a generic Server-PT inline, because it cannot transparently forward as an IDS/IPS.

## 4. Wireless network

Use the common SSID `CampusNet` on all 13 APs. On each AP-PT, configure the wireless interface with WPA2-PSK and AES if available; if a stronger method is supported consistently by all APs and clients in your version, use that instead. Set a single locally chosen strong lab passphrase; do not commit it. Disable unrelated wireless routers/DHCP services. The wired AP port is attached to access VLAN 90 as specified in the inventory. Where the AP model exposes an IP management field, use its reserved IPv4, mask and gateway; if the basic AP-PT model exposes no IP setting, retain the reservation and note this simulator limitation.

Place two APs on opposite sides of each floor, avoiding placement entirely in a closet. For 2.4 GHz use nonoverlapping channels 1, 6 and 11 where configurable; stagger them by floor and position. Suggested A floor 1: 1/6; A floor 2: 11/1; B floor 1: 6/11; B floor 2: 1/6; C floor 1: 11/1; C floor 2: 6/11; outdoors: 6 (adjust based on actual placement). Label coverage areas; this is a conceptual RF plan, not a site survey. Install a compatible wireless module in each laptop if needed (power off, replace module, power on). On each laptop connect to CampusNet with the same security settings, then choose DHCP. Verify all laptops receive 10.50.0.0/23 addresses and can reach gateway 10.50.0.1. Move a wireless client between modeled coverage areas if your version supports it and confirm that the same SSID is selected without changing the IP subnet. Seamless roaming performance is not claimed if Packet Tracer does not model it realistically.

## 5. Verify and save

Use `verification.md` to conduct all 15 tests and capture actual screenshots, including ACL-denied tests. Record real DHCP addresses and outputs. Check `show ip route`, `show ip ospf neighbor`, `show ip dhcp binding`, `show ip nat translations`, `show access-lists`, `show interfaces trunk`. A first ping may time out during ARP resolution; repeat after convergence. Do not mark a test passed until it has actually succeeded. Save the completed simulation as `Campus_CAN_PT821.pkt`, reopen it and retest representative paths.

## 6. GitHub and Copilot

Create or sign into your GitHub account, activate instructor-approved Copilot, then create `advanced-networking-can-lab`. Use the actual Copilot chat for the five prompts in `copilot-design-log.md`; record what Copilot really recommends, your decision and technical reason. Prompt 5 asks for a security review and an improvement; if Copilot does not propose a correction, ask a follow-up and record the actual revision. Never imply ChatGPT output came from Copilot.

Use meaningful milestone commits (design, configurations, simulation, evidence). If using Git from the extracted folder, first create an empty GitHub repository, then run these commands in phases as the work is actually completed:

```bash
git init
git add README.md ip-addressing.md endpoint-inventory.csv cabling.csv static-infrastructure.csv diagrams/ validate_design.py design-validation.txt
git commit -m "Document campus topology and VLSM design"
git branch -M main
# After completing and reviewing the configuration stage:
git add configs/ packet-tracer-build.md public-index.html copilot-design-log.md .gitignore
git commit -m "Add device configurations and Copilot design review"
# After building and verifying the actual simulation:
git add verification.md evidence/ Campus_CAN_PT821.pkt
git commit -m "Add tested Packet Tracer topology and verification evidence"
git remote add origin https://github.com/YOUR-USERNAME/advanced-networking-can-lab.git
git push -u origin main
```

The placeholder URL must be replaced with your actual repository address. If the repository already exists or the remote has an initial commit, follow GitHub's instructions for syncing it instead. Check visibility or share it with the instructor; do not make credentials public. The `.pkt` may contain local lab credentials, so follow instructor-approved repository visibility and avoid using real passwords. If class size limits prevent uploading the .pkt, submit the file directly in the LMS. Submit the actual repo URL and `.pkt` file through Canvas.
