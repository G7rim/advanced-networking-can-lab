# IPv4 addressing and VLSM

Campus parent: `10.50.0.0/16`. Allocate largest networks first on valid boundaries. The number of host bits is the smallest h for which 2^h − 2 ≥ required hosts + growth (gateway included). Point-to-point /30 networks need two usable addresses. Growth is 25% rounded up on wired endpoints; Wi-Fi assumes 300 concurrent clients plus 13 AP reservations and gateway, with 79 extra addresses. Infrastructure reservations use explicit allowances.

| VLAN | Purpose | Required | Growth | Total | Host bits | Usable capacity | CIDR | Mask | Gateway / first router | First usable | Last usable | Broadcast |
|---:|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| 90 | Campus Wi-Fi | 314 | 79 | 393 | 9 | 510 | 10.50.0.0/23 | 255.255.254.0 | 10.50.0.1 | 10.50.0.1 | 10.50.1.254 | 10.50.1.255 |
| 10 | Computer Science | 38 | 10 | 48 | 6 | 62 | 10.50.2.0/26 | 255.255.255.192 | 10.50.2.1 | 10.50.2.1 | 10.50.2.62 | 10.50.2.63 |
| 20 | Business | 26 | 7 | 33 | 6 | 62 | 10.50.2.64/26 | 255.255.255.192 | 10.50.2.65 | 10.50.2.65 | 10.50.2.126 | 10.50.2.127 |
| 30 | Engineering | 34 | 9 | 43 | 6 | 62 | 10.50.2.128/26 | 255.255.255.192 | 10.50.2.129 | 10.50.2.129 | 10.50.2.190 | 10.50.2.191 |
| 40 | Mathematics and Science | 20 | 5 | 25 | 5 | 30 | 10.50.2.192/27 | 255.255.255.224 | 10.50.2.193 | 10.50.2.193 | 10.50.2.222 | 10.50.2.223 |
| 50 | Humanities | 17 | 4 | 21 | 5 | 30 | 10.50.2.224/27 | 255.255.255.224 | 10.50.2.225 | 10.50.2.225 | 10.50.2.254 | 10.50.2.255 |
| 60 | Arts and Communication | 15 | 4 | 19 | 5 | 30 | 10.50.3.0/27 | 255.255.255.224 | 10.50.3.1 | 10.50.3.1 | 10.50.3.30 | 10.50.3.31 |
| 100 | Internal servers | 10 | 8 | 18 | 5 | 30 | 10.50.3.32/27 | 255.255.255.224 | 10.50.3.33 | 10.50.3.33 | 10.50.3.62 | 10.50.3.63 |
| 70 | Administration | 11 | 3 | 14 | 4 | 14 | 10.50.3.64/28 | 255.255.255.240 | 10.50.3.65 | 10.50.3.65 | 10.50.3.78 | 10.50.3.79 |
| 80 | IT Sandbox | 3 | 4 | 7 | 4 | 14 | 10.50.3.80/28 | 255.255.255.240 | 10.50.3.81 | 10.50.3.81 | 10.50.3.94 | 10.50.3.95 |
| 81 | IT Operations | 3 | 5 | 8 | 4 | 14 | 10.50.3.96/28 | 255.255.255.240 | 10.50.3.97 | 10.50.3.97 | 10.50.3.110 | 10.50.3.111 |
| 91 | Building A management | 6 | 4 | 10 | 4 | 14 | 10.50.3.112/28 | 255.255.255.240 | 10.50.3.113 | 10.50.3.113 | 10.50.3.126 | 10.50.3.127 |
| 92 | Building B management | 5 | 4 | 9 | 4 | 14 | 10.50.3.128/28 | 255.255.255.240 | 10.50.3.129 | 10.50.3.129 | 10.50.3.142 | 10.50.3.143 |
| 93 | Building C management | 4 | 4 | 8 | 4 | 14 | 10.50.3.144/28 | 255.255.255.240 | 10.50.3.145 | 10.50.3.145 | 10.50.3.158 | 10.50.3.159 |
| 94 | Core management | 3 | 4 | 7 | 4 | 14 | 10.50.3.160/28 | 255.255.255.240 | 10.50.3.161 | 10.50.3.161 | 10.50.3.174 | 10.50.3.175 |
| 110 | DMZ | 3 | 5 | 8 | 4 | 14 | 10.50.3.176/28 | 255.255.255.240 | 10.50.3.177 | 10.50.3.177 | 10.50.3.190 | 10.50.3.191 |
| 201 | Core–A transit | 2 | 0 | 2 | 2 | 2 | 10.50.3.192/30 | 255.255.255.252 | 10.50.3.193 | 10.50.3.193 | 10.50.3.194 | 10.50.3.195 |
| 202 | Core–B transit | 2 | 0 | 2 | 2 | 2 | 10.50.3.196/30 | 255.255.255.252 | 10.50.3.197 | 10.50.3.197 | 10.50.3.198 | 10.50.3.199 |
| 203 | Core–C transit | 2 | 0 | 2 | 2 | 2 | 10.50.3.200/30 | 255.255.255.252 | 10.50.3.201 | 10.50.3.201 | 10.50.3.202 | 10.50.3.203 |
| 204 | Core–firewall transit | 2 | 0 | 2 | 2 | 2 | 10.50.3.204/30 | 255.255.255.252 | 10.50.3.205 | 10.50.3.205 | 10.50.3.206 | 10.50.3.207 |

## Subnet calculations

- VLAN 90 (Campus Wi-Fi): 314 + 79 = 393; 2^9 − 2 = 510; previous size supports 254; /23, block 512 addresses.
- VLAN 10 (Computer Science): 38 + 10 = 48; 2^6 − 2 = 62; previous size supports 30; /26, block 64 addresses.
- VLAN 20 (Business): 26 + 7 = 33; 2^6 − 2 = 62; previous size supports 30; /26, block 64 addresses.
- VLAN 30 (Engineering): 34 + 9 = 43; 2^6 − 2 = 62; previous size supports 30; /26, block 64 addresses.
- VLAN 40 (Mathematics and Science): 20 + 5 = 25; 2^5 − 2 = 30; previous size supports 14; /27, block 32 addresses.
- VLAN 50 (Humanities): 17 + 4 = 21; 2^5 − 2 = 30; previous size supports 14; /27, block 32 addresses.
- VLAN 60 (Arts and Communication): 15 + 4 = 19; 2^5 − 2 = 30; previous size supports 14; /27, block 32 addresses.
- VLAN 100 (Internal servers): 10 + 8 = 18; 2^5 − 2 = 30; previous size supports 14; /27, block 32 addresses.
- VLAN 70 (Administration): 11 + 3 = 14; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 80 (IT Sandbox): 3 + 4 = 7; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 81 (IT Operations): 3 + 5 = 8; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 91 (Building A management): 6 + 4 = 10; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 92 (Building B management): 5 + 4 = 9; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 93 (Building C management): 4 + 4 = 8; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 94 (Core management): 3 + 4 = 7; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 110 (DMZ): 3 + 5 = 8; 2^4 − 2 = 14; previous size supports 6; /28, block 16 addresses.
- VLAN 201 (Core–A transit): 2 + 0 = 2; 2^2 − 2 = 2; previous size supports 0; /30, block 4 addresses.
- VLAN 202 (Core–B transit): 2 + 0 = 2; 2^2 − 2 = 2; previous size supports 0; /30, block 4 addresses.
- VLAN 203 (Core–C transit): 2 + 0 = 2; 2^2 − 2 = 2; previous size supports 0; /30, block 4 addresses.
- VLAN 204 (Core–firewall transit): 2 + 0 = 2; 2^2 − 2 = 2; previous size supports 0; /30, block 4 addresses.

All 20 allocations are within the /16 and were checked pairwise for overlap using Python ipaddress. The remaining /16 space is reserved for future allocations.

## DHCP and static assignments

- VLAN 10: reserve 10.50.2.1 through 10.50.2.7; DHCP 10.50.2.8–10.50.2.62; DNS 10.50.3.40.
- VLAN 20: reserve 10.50.2.65 through 10.50.2.70; DHCP 10.50.2.71–10.50.2.126; DNS 10.50.3.40.
- VLAN 30: reserve 10.50.2.129 through 10.50.2.136; DHCP 10.50.2.137–10.50.2.190; DNS 10.50.3.40.
- VLAN 40: reserve 10.50.2.193 through 10.50.2.200; DHCP 10.50.2.201–10.50.2.222; DNS 10.50.3.40.
- VLAN 50: reserve 10.50.2.225 through 10.50.2.231; DHCP 10.50.2.232–10.50.2.254; DNS 10.50.3.40.
- VLAN 60: reserve 10.50.3.1 through 10.50.3.6; DHCP 10.50.3.7–10.50.3.30; DNS 10.50.3.40.
- VLAN 70: reserve 10.50.3.65 through 10.50.3.70; DHCP 10.50.3.71–10.50.3.78; DNS 10.50.3.40.
- VLAN 80: reserve 10.50.3.81 through 10.50.3.82; DHCP 10.50.3.83–10.50.3.94; DNS 10.50.3.40.
- VLAN 90: reserve 10.50.0.1 through 10.50.0.14; DHCP 10.50.0.15–10.50.1.254; DNS 10.50.3.40.
- IT Operations VLAN 81 is static only; authorized workstation and printer are listed in endpoint-inventory.csv.
- Servers, management, DMZ and transit networks use static addressing. DMZ has no internal DNS dependency.
- Core uses 10.50.3.205; firewall inside 10.50.3.206. On VLANs 201–203 core uses first usable and building router uses second.
- Firewall outside 203.0.113.2/30; ISP 203.0.113.1/30; public Web mapping 203.0.113.10 (ISP routes /32 to firewall). External network 198.51.100.0/24, gateway .1. These are simulated documentation ranges, not public Internet addresses.
