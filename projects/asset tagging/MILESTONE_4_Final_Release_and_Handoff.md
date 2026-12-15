---
layout: default
title: "Milestone 4: Final Release and Client Handoff"
---

# Milestone 4: Final Release and Client Handoff

**Project:** Python Asset Tagging and Lab Asset Directory  
**Contributors:** James T. Jordon and Cameron Shellenbarger  
**Final course stage:** Release, documentation, and handoff  
**Development build:** V3.0; the assignment's requested release tag is `v1.0`

## The Finished Project

On December 10, we finished tagging the remaining equipment in JL354. Cameron built the first searchable directory on his portfolio. We refined it together, and he helped me add our shared project files to my portfolio. Staff can search either copy by asset ID, model, or room.

The final directory holds 157 equipment records. Scanning a physical QR tag in JL354 or JL357 opens that asset’s page on Cameron’s site. All 82 JL354 pages in the saved directory point to model images included with the site.

## Final Directory Coverage

| Room | HTML asset records |
| --- | ---: |
| JL354 | 82 |
| JL357 | 75 |
| **Total** | **157** |

The directory includes PCs, monitors, keyboards, mice, chairs, and televisions. These totals describe the published record collection in the supplied portfolio snapshot. The saved CSV files contain 154 rows, so the page count should not be presented as a newly certified physical audit count.

## Client Handoff

The [user guide](USER_GUIDE.md) gives a new user two ways to access the project: open the hosted directory or download the portfolio files and view the directory locally. It explains the controls, gives a concrete example record, and describes how to update the data without losing the connection between an equipment label and its webpage.

The guide follows our approved implementation: find a record, open its details, and use its direct link in the label workflow.

| Handoff task | What the user does | What successful use looks like |
| --- | --- | --- |
| Find an asset | Search a room, asset ID, equipment type, or model | Matching records remain visible |
| Read the record | Choose Preview or Open page | The asset details and any supplied image are readable |
| Reach the record from the equipment | Use the label's QR link or the record's direct URL | The browser opens the intended asset record |

Our final project tests passed. The screenshots show the working portfolio navigation, directory, embedded preview, and standalone asset page. The photographs show JL354 label preparation and labels attached to JL357 equipment, and the phone screenshot shows a mobile asset page. A dated test from the final tagged release is a separate release record and should identify the exact download used.

![A JL357 mouse with its asset ID, room, and QR label](jl357-mouse-label.jpeg)

*Figure 1. The MI-008 label on a Logitech G502 HERO connects a physical item to the asset-record workflow.*

![A mobile browser displaying the KB-009 record](mobile-kb009-record.png)

*Figure 2. The mobile view shows the Corsair K55 keyboard record, its image, room JL357, and owning department.*

## Release and Maintenance

[RELEASE_NOTES.md](RELEASE_NOTES.md) contains the prepared description for the required GitHub Release. Our development stages are called V1.0, V2.0, and V3.0. The final assignment separately requests a release tagged `v1.0`; those are two different uses of version labels. A release is not documented as published until the actual GitHub tag and Release URL exist.

Maintaining the project means keeping the CSV, individual pages, images, and directory in agreement. The website snapshot includes three JL354 pages not present in its saved CSV: `354-KB-013`, `354-TV-001`, and `354-TV-002`. The JL357 CSV also uses HP Z22M where ten monitor pages use HP Z22N. These differences should be checked against the current equipment before a future rebuild or a claim that the data is authoritative. They do not change the fact that the directory pages open correctly.

## Service Learning Reflection

This project solves a small problem that becomes frustrating when nobody owns it: knowing what equipment is in a room and how to identify a particular item. Instructors, lab staff, student workers, and IT support teams could use a tool like this to look up an item without starting from a paper list or opening every spreadsheet tab. Working on the project made us think more carefully about the person standing beside the equipment. They need a readable label, a page that opens on a phone, and information that helps them recognize the item quickly.

The project also showed us how much everyday IT work depends on details that are easy to dismiss. A duplicate ID can replace a page. A changed filename can break a printed QR link. A picture makes a record easier to recognize, but somebody still has to verify its room and model. Those are practical lessons in asset management, documentation, and change control. In a cybersecurity or support role, I would bring the same habit to larger systems: understand the equipment, keep the records consistent, test the path a user will follow, and leave instructions someone else can use after I step away.

## Portfolio Entry

**Python Asset Tagging and Lab Asset Directory:** A collaborative project with Cameron Shellenbarger that uses Python and CSV records to generate equipment webpages for labs JL354 and JL357. Cameron built the first searchable directory. We refined it together and set up a working copy on each portfolio. The tags in both rooms open the asset pages on Cameron’s site.

- [Project repository](https://github.com/jjordon237/CYBR-2600-Professional-Portfolio)
- [Lab Asset Directory](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/index.html)
- [Project file library](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/files.html?folder=coursework%2FAssetTagging)
- [James Jordon's portfolio](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/)

## Attribution and Responsible AI

Cameron supplied the shared site kit used to bring the directory into our portfolios. AI helped with the website integration and the white backgrounds on our downloaded model pictures. ChatGPT helped draft the documentation and check it against the project files.
