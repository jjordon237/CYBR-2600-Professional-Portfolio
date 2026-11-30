### Protocol Evidence and Diagnostic Playbook

**Course:** CYBR-2102 — Cyber Operations (Cisco CCNA Security)  
**Semester:** Autumn 2026  
**Knowledge Area:** Connection Security  
**Crosscutting Concepts:** Confidentiality, Integrity, Risk, Adversarial Thinking, Systems Thinking, Responsible AI  
**Skills Demonstrated:** Network traffic analysis, protocol identification, packet inspection, Wireshark display filtering, network diagnostics, evidence handling, AI verification, and SOC analysis.

#### Overview

This artifact demonstrates how cybersecurity professionals utilize Wireshark to capture, filter, and analyze network traffic. The investigation focused on comparing Telnet and SSH and determining what useful information SOC analysts can obtain from encrypted communications.

**Investigation Question:** How can a SOC analyst utilize packet captures to distinguish encrypted from unencrypted network communications, and what limitations exist when interpreting this information?

#### What I Did

Utilizing the approved Cisco Cybersecurity Lab virtual machine through VirtualBox, I conducted multiple packet captures using Wireshark. I initially examined web browsing traffic before comparing Telnet and SSH connections to localhost within the training environment.

I then extended my investigation by examining protocols present while watching approximately three YouTube Shorts on November 15, 2026. This allowed me to gain a better understanding of modern encrypted network communications and the importance of selecting appropriate display filters.

#### Diagnostic and Packet Analysis Workflow

| Step | Action | Tool or Filter | Purpose |
|---|---|---|---|
| 1 | Prepare the approved training environment | VirtualBox / Cisco Lab VM | Establish an authorized testing environment |
| 2 | Capture separate training sessions | Wireshark; `any` for localhost sessions | Collect packets for analysis |
| 3 | Examine Telnet traffic | `telnet` | Identify readable session information |
| 4 | Examine SSH traffic | `ssh` | Compare session protection and visible metadata |
| 5 | Test the AI-recommended filter on the separate browsing capture | `tcp.port == 23 \|\| tcp.port == 22` | Identify traffic using standard Telnet and SSH ports |
| 6 | Examine browsing traffic on `enp0s3` | `quic` | Identify QUIC traffic |
| 7 | Verify packet fields and counts | Wireshark packet details and status bar | Confirm protocol, endpoints, ports, and displayed packet totals |
| 8 | Document findings | Evidence record | Record observations, limitations, and conclusions |

#### Telnet and SSH Protocol Comparison

| Security Characteristic | Telnet | SSH |
|---|---|---|
| Default TCP Port | 23 | 22 |
| Encryption | None in standard Telnet | Encrypted session traffic after key exchange |
| Source and Destination IPs | Visible | Visible |
| Packet Metadata | Visible | Visible |
| Authentication Credentials | Potentially readable | Protected within the encrypted session |
| Commands and Responses | Potentially readable | Encrypted |
| Initial Protocol Negotiation | Readable | Some identification and key-exchange information is visible |
| Security Risk | Interception of sensitive information | Vulnerable configurations or outdated implementations |
| SOC Analyst Limitation | Cannot prove unauthorized interception occurred | Cannot directly determine commands executed from encrypted packets alone |

My separate localhost Telnet capture showed a readable login prompt in Frame 79 and a password prompt in Frame 115. The SSH capture showed protocol identification in Frame 30 and key-exchange activity in Frame 35. This confirms that some initial SSH negotiation is visible even though subsequent session content is protected. No actual credentials are included here.

#### Evidence

The following sanitized evidence excerpts were obtained from my Week 5 Wireshark activity conducted on November 15, 2026.

**Evidence 1 — Display Filter Verification**

| Evidence Field | Observed Result |
|---|---|
| Tool | Wireshark |
| Environment | Cisco Cybersecurity Lab VM |
| Interface | enp0s3 |
| Initial Filter | `tcp.port == 23 \|\| tcp.port == 22` |
| Filter Accepted | Yes (written lab record) |
| Matching Packets | 0 (written lab record) |
| Revised Exploratory Filter | `quic` |
| Total Captured Packets | 25,292 |
| Matching QUIC Packets | 22,372 |
| Percentage of Captured Packets | 88.5% |

![Sanitized QUIC display filter and packet statistics](/images/quic-filter-verification.png)

*Figure 1 — QUIC filter verification. Wireshark displays 22,372 matching packets out of 25,292 captured packets (88.5%). This is a packet-count percentage, not a bandwidth measurement. The earlier zero-match result is documented in my written lab record rather than shown in this screenshot.*

**Evidence 2 — Packet-Field Verification**

| Evidence Field | Observed Result |
|---|---|
| Frame Number | 177 |
| Source IP Address | Redacted — external endpoint |
| Destination IP Address | Redacted — lab virtual machine |
| Transport Protocol | UDP |
| Source Port | 443 |
| Destination Port | 58752 |
| Identified Protocol | QUIC IETF |

![Sanitized Frame 177 UDP and QUIC protocol verification](/images/quic-frame-177-verification.png)

*Figure 2 — Frame 177 confirms QUIC over UDP. IP and MAC addresses and unrelated information are excluded from the public evidence excerpt.*

The packet details confirmed that this QUIC packet utilized UDP rather than TCP. They did not independently establish the identity or purpose of the remote system. All credentials, identifying addresses, raw captures, and complete vendor answers have been excluded from this public artifact.

#### Investigative Limitations and Next Steps

Although encrypted traffic prevents SOC analysts from directly reading protected application content, packet captures can still provide valuable metadata such as IP addresses, timestamps, port numbers, packet lengths, and communication patterns.

The presence of QUIC traffic does not independently prove that every captured QUIC packet originated from YouTube Shorts. My next step would be to corroborate the traffic with available endpoint activity, application records, authentication logs, or other authorized security monitoring tools. The exact original capture time window would also need to be preserved for repeatability.

#### AI Use & Verification

ChatGPT (OpenAI) was utilized to assist with identifying potential Wireshark display filters, comparing Telnet and SSH, and organizing the results of my investigation. My original lab record dates this exercise November 15, 2026.

The original AI-recommended display filter was `tcp.port == 23 || tcp.port == 22`. I personally tested this filter within the approved browsing capture. Although Wireshark accepted the filter, it returned zero matching packets, according to my written lab record.

After reviewing the available network traffic, I utilized the `quic` display filter instead. I verified the results through two evidence checks:

1. **Packet Count Verification:** I compared the total captured packets with the number displayed after applying the QUIC filter, confirming approximately 88.5% of the captured packets matched the filter (Figure 1).
2. **Packet-Field Verification:** I examined Frame 177 and confirmed UDP, source port 443, destination port 58752, and QUIC protocol identification (Figure 2).

The original AI recommendation was appropriate for identifying standard Telnet and SSH port traffic but was not appropriate for my separate browsing investigation. This demonstrated the importance of independently verifying AI recommendations rather than accepting their results without supporting evidence.

The available AI exchanges and private evidence are intended for Blackboard, not public publication. The full original AI response is not available in the recovered record; it has not been reconstructed as a historical transcript. ChatGPT also assisted with organizing and revising this public artifact.

#### Revision Following Feedback

My original interpretation suggested that the external IP address identified within the packet capture could be assumed to be a YouTube gateway.

Following instructor feedback regarding evidence correlation and unsupported assumptions, I revised my conclusion to state that the packet capture established communication between two endpoints utilizing QUIC over UDP. The identity and role of the external endpoint require additional corroborating evidence.

This revision, documented in Professional Practice 2, improved the accuracy, integrity, and reproducibility of my investigative documentation.

#### What I Learned

Throughout this activity, I gained a deeper understanding of how different network protocols transmit information and how encryption protects sensitive communications. I also learned that a correctly functioning display filter can return zero results and that this does not necessarily indicate a problem with the software.

SOC analysts must understand the context of the investigation before selecting appropriate tools, filters, and evidence sources. Most importantly, observations and assumptions must remain separate throughout the investigative process.

#### Cybersecurity Connection

The confidentiality and integrity of network communications are fundamental components of cybersecurity. Unencrypted protocols such as Telnet introduce unnecessary risks because sensitive information may be exposed during transmission. Secure alternatives such as SSH help mitigate these risks through encryption.

For example, within my Appalachian Valley Medical Center (AVMC) simulation, secure network communications would be essential when administering network infrastructure and systems supporting electronic health records. SOC analysts could utilize network metadata to investigate unexpected communications, suspicious connection patterns, and potential security policy violations without necessarily requiring access to encrypted application content.

#### Professional Connection

Network traffic analysis is utilized by SOC analysts, network administrators, incident responders, cybersecurity engineers, and digital forensic investigators. The ability to identify network protocols, interpret packet metadata, recognize investigative limitations, and independently verify AI recommendations is particularly important for Tier 1 SOC analysts.

This activity strengthened my ability to document reproducible investigations, communicate evidence-based findings, and recognize when additional evidence or escalation is necessary.

#### References

- Cisco NetAcad — Lab 2.4.8: Use Wireshark to Compare Telnet and SSH Traffic.
- [Wireshark Display Filter Reference](https://www.wireshark.org/docs/dfref/)
- [Wireshark QUIC Protocol Reference](https://www.wireshark.org/docs/dfref/q/quic.html)
- Week 5 Wireshark Activity — November 15, 2026 (private course record).
- Professional Practice 2 — Reproducibility and Feedback (private course record).
