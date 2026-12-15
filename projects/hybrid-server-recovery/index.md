---
layout: default
title: "Hybrid AWS Server Backup & Recovery"
---

# Hybrid AWS Server Backup & Recovery

**NET2220 Server Management · Hocking College · December 2026**  
Academic AWS Learner Lab and local virtual machine; not a production deployment.

## Objective

Build a hybrid Windows and Linux environment that demonstrates controlled access, repeatable backup and restoration, independent service validation and documented handoff.

## Architecture

<div class="architecture">
<div>Local Linux VM<br><small>Dedicated temporary lab profile</small></div><div>Linux EC2<br><small>IAM instance role</small></div><div>Windows EC2<br><small>IAM instance role</small></div>
<div class="arch-wide">↓ Private Amazon S3 bucket — onprem, linux and windows prefixes ↓</div>
<div class="arch-wide">Separate restore destinations → SHA-256 comparisons against original files</div>
</div>

## Implementation

- Configured Amazon EC2 Linux and Windows Server 2022, nginx, IIS, SMB, storage, security groups and least-privilege identities.
- Verified EC2 access via IAM instance roles and used a dedicated temporary credential profile for the local VM; removed only that profile after the lab.
- Uploaded backups from each of the three environments to separate private S3 prefixes. Restored into separate locations rather than overwriting original files.
- Compared SHA-256 hashes of selected original and restored files.
- Tested independent service checks and exit statuses using Bash and PowerShell.

## Representative evidence

| Test | Recorded result |
| --- | --- |
| Linux recovery | Original and restored notice file hashes matched. |
| Windows recovery | Original and restored notice file hashes matched. |
| Local Linux VM recovery | Original and restored record file hashes matched. |
| Linux automation | Healthy exit 0; deliberate nginx outage produced exit 1 even though backup passed; after restarting, webpage and health check succeeded. |
| Windows automation | Healthy exit 0; stopped W3SVC produced exit 1 while backup passed; service restart, HTTP 200 and subsequent exit 0 confirmed recovery. |
| Linux restore permission failure | Separate correctly owned and writable restore destination resolved the error; downloads succeeded. |

The results above summarize the recorded milestone evidence. They are not presented as new final retests or proof of production readiness.

## What I learned

A completed upload does not guarantee a usable restore, and a successful backup does not establish webpage availability. Separate checks, explicit exit statuses, and matching hashes provide independent evidence of specific outcomes. Hash equality shows matching bytes, not that a file is clean or trustworthy; recovery files should be handled separately until appropriate checks are complete.

I documented recovery steps, failure diagnosis and handoff procedures to help a subsequent authorized administrator understand the environment. Raw credentials, private account identifiers, endpoints and full academic screenshots are not published.

[Technical work](../../technical-work/) · [Portfolio home](../../)
