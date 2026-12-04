# Final checks before submission

## Supplied project

- Filename: `Campus_CAN_PT821.pkt`
- Size: 311,623 bytes
- SHA-256 at packaging: `d96c5d1729e0a8ac940cec6545b4546d11bf9e29efc115a2f5f7721cb104d795`
- The native file is an unchanged copy of the supplied attachment. The hash checks file identity, not simulation functionality. The reference topology and configurations are the planned design, not a verified export from this file.

## Packet Tracer

- [ ] Open the supplied file and allow links to converge. Confirm the six floor closets, 45 lab PCs (20/10/15), 27 lecture PCs, 43 office PCs, 43 printers and required server-room devices. Confirm AP placement on all six floors and outside.
- [ ] On CORE-RTR1 run `show ip ospf neighbor` and `show ip route`. Check all three neighbors.
- [ ] On CORE-SW1 and distribution switches run `show interfaces trunk`. Compare actual ports and allowed VLANs with cabling.csv and configs/.
- [ ] Confirm actual client DHCP, static infrastructure addresses, wireless association, DNS, and server services.
- [ ] Complete all 15 tests in verification.md, including public web access and the two intentional security denials. Record actual results and screenshots from this file.
- [ ] Check the AP and server devices are operational rather than just labeled. Document unsupported device functions and any differences from the reference design.
- [ ] Save, reopen and retest the final project. Update the addressing and configuration documentation if any actual settings differ.

## Copilot and GitHub

- [ ] Sign in to the student's GitHub account and use GitHub Copilot to run the five prompts in copilot-design-log.md. Record actual recommendations, decisions and technical reasons, including at least one improvement.
- [ ] Review the files and native project for passwords, tokens or private information; do not publish actual credentials. Use instructor-approved visibility and grant instructor access.
- [ ] Create `advanced-networking-can-lab` at https://github.com/new. Upload the contents of this extracted folder, not the ZIP itself. Commit design documentation, configuration work, and final validation evidence at meaningful milestones; do not invent a past commit history.
- [ ] Verify instructor access to the actual repository URL.
- [ ] Submit the final .pkt file, repository URL and required screenshots on Canvas.
