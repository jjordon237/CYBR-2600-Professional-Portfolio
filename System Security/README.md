---
layout: default
title: "Readme"
---

# System Security — Cybersecurity Playbook

This page documents how I am building practical cybersecurity investigation skills through structured coursework, evidence review, and careful analyst reasoning. The materials are educational portfolio examples; they do not describe unauthorized testing or production incident response.

**Course:** Cisco CCNA Security (2026AU-CYBR-2102-C535) — CYBR-2102 Cyber Operations  
**Semester:** Autumn 2026  
**Primary Knowledge Area:** System Security

## Artifacts

### [Artifact 1: Security Event Investigation and Log Analysis](./System_Security_Artifact_1.md)

**Knowledge Area:** System Security  
**Training Source:** Cisco NetAcad — Data and Tools for Defense Analysts

This artifact brings together investigative methods learned from three guided Frothly scenarios. Each scenario remains a separate training activity.

| Activity | Investigative focus | Key lesson |
| --- | --- | --- |
| 4.1 — Evidence in the Cloud | Cloud logs and S3 changes | Time windows and sourcetypes help narrow evidence without proving intent. |
| 4.2 — Through the Looking Glass | Authentication and identity activity | A username-only filter may miss related activity from the same IP or other accounts. |
| 4.3 — Infected | Symantec and Windows event information | Antivirus messages and host summaries require corroboration before declaring compromise. |

### [Artifact 2: Protocol Evidence and Diagnostic Playbook](./protocol-evidence-diagnostic-playbook-Artifact%202.md)

**Primary Knowledge Area:** Connection Security (cross-referenced under System Security)  
**Training Source:** Cisco NetAcad — Lab 2.4.8: Use Wireshark to Compare Telnet and SSH Traffic  
**Activity Date:** November 15, 2026

This hands-on investigation examines Telnet and SSH communications in the approved Cisco Cybersecurity Lab VM, as well as QUIC traffic in a separate browsing capture. The artifact includes a reproducible workflow, protocol comparison, sanitized evidence, AI verification, and a revision following instructor feedback.

| Topic | Observation |
| --- | --- |
| Telnet | Standard Telnet does not encrypt session content. |
| SSH | Session content is encrypted after key exchange; initial negotiation and network metadata remain visible. |
| QUIC | 22,372 of 25,292 packets matched the QUIC filter in my separate browsing capture (88.5%). |
| AI verification | The initial Telnet/SSH port filter was accepted but returned zero matches in the browsing capture, according to my written lab record. |

#### Sanitized Evidence — Artifact 2

![QUIC display filter and packet statistics](./quic-filter-verification.png)

*Figure 1 — QUIC filter verification: 22,372 matching packets out of 25,292 captured packets.*

![Frame 177 UDP and QUIC protocol verification](./quic-frame-177-verification.png)

*Figure 2 — Frame 177: UDP and QUIC protocol identification. Network addresses have been removed for public evidence handling.*

## Skills Demonstrated

- Selecting and interpreting security-relevant log sources
- Using time, host, account, IP, and event details to organize an investigation
- Distinguishing observations from hypotheses
- Recognizing the limits of narrow searches and alert counts
- Network traffic and protocol analysis using Wireshark
- Display filtering and packet-field verification
- Comparing encrypted and unencrypted communications
- Documenting sensible follow-up checks and escalation information
- Evidence sanitation and responsible AI use
- Reviewing AI-assisted writing for accuracy and attribution

## Cybersecurity and Professional Connection

Secure communications support confidentiality and integrity. In my Appalachian Valley Medical Center (AVMC) simulation, secure protocols and authorized network monitoring would help protect hospital infrastructure and services supporting electronic health records. These skills are relevant to Tier 1 SOC analysts, network administrators, and incident responders.

## Evidence and Academic Integrity

Artifact 1 used **vendor-provided Splunk views**. I interpreted the supplied walkthroughs rather than executing searches in a live environment. Artifact 2 documents packet captures I personally performed within the approved training VM. These activities are separate and are not presented as evidence of a single incident.

The linked protocol artifact explains how AI recommendations were checked against observed packet counts and packet fields. I publish my original reasoning, not vendor slides, answer keys, credentials, raw captures, private account data, or claims of completed hands-on actions I did not perform. Observations are distinguished from assumptions, and unsupported conclusions are identified as requiring further verification.

## Repository Structure

```text
System Security/
├── README.md
├── System_Security_Artifact_1.md
├── protocol-evidence-diagnostic-playbook-Artifact 2.md
├── quic-filter-verification.png
└── quic-frame-177-verification.png
```

## Resources

- [Wireshark Display Filter Reference](https://www.wireshark.org/docs/dfref/)
- [Wireshark QUIC Protocol Reference](https://www.wireshark.org/docs/dfref/q/quic.html)

## Next Steps

I plan to expand this playbook with additional original artifacts and demonstrations of evidence-based analysis as I advance through my cybersecurity coursework.
