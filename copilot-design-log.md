# GitHub Copilot design log

**Evidence status: pending real Copilot interactions.** The following are five meaningful prompts prepared for the actual GitHub Copilot session, with technical evaluation criteria. They are not claimed to be Copilot's outputs. Paste the prompts into GitHub Copilot, replace every pending field with the actual response summary and your decision, and include a screenshot or exported chat excerpt if instructor requires it. If Copilot's first answer is correct, do not invent an error; ask it to review and improve the design, and document the actual correction or improvement.

## Interaction 1 — Endpoint counts and access switching

**Prompt:** Calculate all wired endpoints for a campus with three buildings. A has 20 and 10 lab PCs, 10 lecture PCs and 18 offices with one PC and printer each. B has 15 lab PCs, nine lecture PCs and 14 offices with one PC and printer each. C has eight lecture PCs and 11 offices with one PC and printer each. Allocate floors, add two APs per floor, and select 24-port access switches without exceeding port capacity.

**Actual Copilot recommendation:** Pending.

**Actual decision (accepted/modified/rejected):** Pending.

**Technical evaluation:** Expected wired counts A=76, B=52, C=30, total=158. The proposed floor allocation uses nine access switches, with the Gigabit uplink separate from FastEthernet access ports. All required 45 lab PCs must appear individually. Verify capacity against endpoint-inventory.csv.

## Interaction 2 — VLSM subnet calculation

**Prompt:** Within 10.50.0.0/16, propose nonoverlapping VLSM networks for departmental endpoint counts CS 37, Business 25, Engineering 33, Math/Science 19, Humanities 16, Arts 14, Administration 10, plus IT Sandbox and IT Operations (two each), servers, four management subnets, DMZ, four /30 links, and wireless with 300 concurrent clients and 13 AP reservations. Include gateway and growth, and calculate valid first/last addresses and broadcast addresses. Explain minimal prefix sizes.

**Actual Copilot recommendation:** Pending.

**Actual decision (accepted/modified/rejected):** Pending.

**Technical evaluation:** Include the gateway in each LAN's required count. A /27 supports only 30 usable addresses, so Business with 25 endpoints, gateway and seven growth addresses needs /26. Wi-Fi needs /23. Compare each answer with ip-addressing.md, verify boundaries and overlap, and use the offline validator.

## Interaction 3 — OSPF and common wireless VLAN

**Prompt:** Design an OSPF area 0 campus using three building 2911 routers, one core 2911 router, three 2960 distribution switches and a core 2960. Use a unique /30 transit VLAN for each building and a separate shared wireless VLAN 90. Suggest router subinterfaces, trunk allowed VLANs, passive-interface choices and default routing toward a dedicated firewall. Avoid a second wireless default gateway.

**Actual Copilot recommendation:** Pending.

**Actual decision (accepted/modified/rejected):** Pending.

**Technical evaluation:** Each building has a different transit network and OSPF neighbor relationship to core. VLAN 90 is bridged across switches, but only CORE-RTR1 routes it. Floor trunks must not carry the transit VLANs. DHCP pools must be on the routers serving their VLANs. Check OSPF adjacency after configuration.

## Interaction 4 — DHCP, static addresses and wireless

**Prompt:** Review the addressing and endpoint inventory in this project. Write Cisco IOS DHCP pools with exclusion ranges for gateway and static printers/APs. Use internal DNS 10.50.3.40. Design CampusNet with identical strong supported wireless authentication and AP placement in all six floors and outdoors. Flag Packet Tracer limitations, including AP management IP and RF modeling.

**Actual Copilot recommendation:** Pending.

**Actual decision (accepted/modified/rejected):** Pending.

**Technical evaluation:** Do not permit DHCP to allocate reserved addresses. Wi-Fi DHCP range starts 10.50.0.15. IT Operations and infrastructure remain static. All wireless locations use the same SSID/security and VLAN 90. Do not claim roaming or RF performance without actual simulation evidence.

## Interaction 5 — Security review and correction/improvement

**Prompt:** Critically review the following deliberately insecure design proposal: put the public web server on the administration LAN; publish the whole campus using unrestricted inbound NAT; allow the IT Sandbox to reach all administrative systems; allow any source to SSH into network infrastructure. Explain each risk and propose a corrected three-zone DMZ firewall, restricted TCP/80 publication, PAT, sandbox ACL and management ACL suitable for Packet Tracer. Also distinguish an ACL-based firewall from a stateful firewall. Review the project's CAMPUS-FW1 configuration and suggest one concrete improvement if supported.

**Actual Copilot recommendation:** Pending.

**Actual decision (accepted/modified/rejected):** Pending.

**Actual correction or improvement made:** Pending; record the original recommendation, changed command/design, and why the revised option is technically better.

**Technical evaluation:** Reject the deliberately insecure proposal because it exposes administrative assets. A separate DMZ, TCP/80-only mapping to the web server, deny-by-default outside ACL, sandbox restrictions, and IT-only VTY ACL are required. A TCP established flag is not complete stateful inspection. Verify both permitted and blocked paths in Packet Tracer and document any simulator command limitations.
