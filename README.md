# Advanced Networking Lab: AI-Assisted Campus Area Network Design

Course: Advanced Networking | Semester project | December 4, 2026

## Project overview

This campus design connects three two-story academic buildings, the Building A central server room, and an outdoor student common area. It supports departmental separation, wired and wireless access, centralized services, routed building links, a simulated ISP and a dedicated DMZ. This repository combines the campus design documents, reference configurations and the supplied native Packet Tracer project, `Campus_CAN_PT821.pkt`. The design inventory describes the intended implementation; the supplied simulation has not been independently opened or tested in this environment. Earlier manual-build screenshots are retained as development evidence, not as proof that the supplied simulation passes the final tests. See `verification.md` and `FINAL-CHECKS.md`. Actual GitHub Copilot interactions remain to be recorded.

![Campus logical topology](diagrams/campus-topology.png)

## Physical inventory

| Building | Classrooms | Lab PCs | Lecture PCs | Office PCs | Office printers | Total wired endpoints | Floor access switches | APs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 12 | 30 | 10 | 18 | 18 | 76 | 4 | 4 |
| B | 10 | 15 | 9 | 14 | 14 | 52 | 3 | 4 |
| C | 8 | 0 | 8 | 11 | 11 | 30 | 2 | 4 |
| Total | 30 | 45 | 27 | 43 | 43 | 158 | 9 | 12 |

One additional AP serves the outdoor area. Each of the six floors has a dedicated labeled closet. Building A has two switches per floor; Building B floor 1 also has two switches because 24 ports are insufficient. All office, lecture and lab devices are individually listed in `endpoint-inventory.csv`. The assignment does not specify a floor-level departmental distribution; the proposed allocation is documented in that inventory. Add seven wireless test laptops (one per floor and one outdoors) in addition to the 158 wired endpoints.

## Architecture and addressing

The hierarchical design has nine access switches, three building distribution switches, one core switch, one server switch, one DMZ switch, one external switch and six routers (three building gateways, core, dedicated firewall router and ISP). Use Cisco 2960-24TT switches and 2911 routers, or equivalents with compatible ports. Building gateways use router-on-a-stick 802.1Q subinterfaces. OSPF area 0 runs across three isolated /30 transit VLANs. The core originates a default route toward the firewall. The wireless VLAN is bridged over the campus backbone so all APs use the same subnet and SSID. Fiber is preferred for building backbone links; if the simulated 2960 ports accept only copper, use the documented copper equivalent and label the links as planned fiber. The baseline is a single-core design to keep the simulation manageable; redundant uplinks/core devices with STP and first-hop redundancy are recommended for a production installation, but not configured in this baseline.

Twenty VLSM allocations from 10.50.0.0/16 support six departments, administration, a sandbox, authorized IT operations, wireless, internal servers, management, DMZ and transit networks. The assumed wireless concurrency is 300 users with growth and AP reservations. DHCP is configured locally on building routers and on the core for Wi-Fi; infrastructure and printers are static. See `ip-addressing.md` for all masks, calculations, gateways, host ranges and broadcasts.

## Security and services

A dedicated three-interface IOS router named CAMPUS-FW1 represents a hardware firewall using Packet Tracer-supported ACLs, NAT/PAT and static HTTP port translation. It separates outside, campus and DMZ interfaces. In the reference configuration, only TCP/80 on the mapped public address is published; outside traffic to private addresses is explicitly denied. Outbound ICMP and TCP return traffic is supported. Internal DNS is used; the simulation does not claim full Internet UDP support or a production stateful firewall. The sandbox can use its gateway, DNS and outbound Internet, but cannot access other campus networks. General user VLANs cannot reach switch-management, transit, IT operations or sandbox networks. Authorized IT operations is separate from the sandbox; restrict SSH with the supplied VTY ACL and configure credentials locally. The IDS/IPS is represented by a labeled Server-PT attached to the server switch; optional SPAN is provided for inspection of the server uplink if the simulator supports it. UPS, NAS, KMS and proxy are labeled representations; their proprietary functions are not simulated.

The internal server room contains two application servers, primary and backup file servers, print server, NAS, DNS, IDS/IPS and KMS, plus a UPS representation. The DMZ contains a separate public HTML server and proxy representation. The simulated Internet has one external PC and one external HTTP server. External addressing uses RFC 5737 documentation networks, not the real Internet.

## Repository files

| File | Purpose |
|---|---|
| `ip-addressing.md` | Complete IPv4/VLSM design and DHCP ranges |
| `endpoint-inventory.csv` | All wired endpoints and APs, with exact switch port and VLAN |
| `cabling.csv` | Complete port-to-port connection schedule |
| `static-infrastructure.csv` | Static device address schedule |
| `configs/` | Individual Cisco IOS configuration drafts |
| `packet-tracer-build.md` | Step-by-step construction, server and wireless configuration |
| `copilot-design-log.md` | Prompts and technical validation criteria; actual Copilot answers pending |
| `verification.md` | 15 required test procedures; final-file results pending |
| `diagrams/` | Logical topology PNG, SVG and editable DOT source |
| `validate_design.py` | Offline addressing, inventory and port consistency checks |
| `design-validation.txt` | Actual offline validation output (not simulator results) |
| `evidence/` | Earlier manual-build evidence and location for final-file screenshots |
| `Campus_CAN_PT821.pkt` | Supplied native project, preserved byte-for-byte |
| `FINAL-CHECKS.md` | Final testing, repository and submission checklist |

## Implementation and submission

Open `Campus_CAN_PT821.pkt` in Packet Tracer. Compare the actual topology, interfaces and settings against the reference files; revise documentation if the implementation differs. Save any tested updates to the same project file. Use GitHub Copilot for the documented interactions, add actual responses and evaluation, perform every verification test, and add screenshots. Publish the project with commits at meaningful milestones. Before submitting, verify that the instructor can open the repository. Submit the repository URL and the genuine .pkt file separately in the LMS. Do not include private credentials in the repository.

## References

- Cisco, Configure Network Address Translation: https://www.cisco.com/c/en/us/support/docs/ip/network-address-translation-nat/13772-12.html
- Cisco, Configure Commonly Used IP ACLs: https://www.cisco.com/c/en/us/support/docs/ip/access-lists/26448-ACLsamples.html
- Cisco, IP Addressing Configuration Guide: Configuring NAT for IP Address Conservation: https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-addressing/b-ip-addressing/m_iadnat-addr-consv-xe.html
- Project assignment: Module 3, Advanced Networking Lab: AI-Assisted Campus Area Network Design (provided course instructions).
