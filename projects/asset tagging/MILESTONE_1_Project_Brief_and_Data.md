---
layout: default
title: "Milestone 1: Project Brief and Starting Data"
---

# Milestone 1: Project Brief and Starting Data

**Project:** Python Asset Tagging and Lab Asset Directory  
**Contributors:** James T. Jordon and Cameron Shellenbarger  
**Course:** Python Essentials, Fall 2026  
**Project option:** Lab asset inventory, using the instructor-approved CSV-to-HTML approach

## The Client and the Problem

After extensive research and time within the cybersecurity computer labs over the last year and a half, it was determined that neither lab possessed a working Lab Asset roster. Utilizing Python script, HTML pages, and locally hosted pictures, Cameron and I wanted someone in the cybersecurity labs to be able to identify a piece of equipment without searching through a spreadsheet or asking who last used it. Our project focuses on the specific computer-related assets in rooms JL354 and JL357 in John Light Hall at Hocking College. This includes PCs, monitors, keyboards, and mice as well as ancillary items such as gaming chairs and wall-mounted televisions. Looking at the people that may one day use it in mind, we designed it for the instructors, students, and staff who use and help maintain those rooms as well as a template for other departments to follow.

An equipment name alone is not always enough, and serial numbers of each piece of equipment may be small or hard to find each and every time. A room can have several keyboards, monitors, or mice of the same model. We needed a way to connect a particular item to its record, show which room it belongs in, and make that information easy to open. Our approach was to give each asset an identifier and a webpage, then connect that webpage to a physical QR label tagged to that specific asset.

## Why It Matters

Accurate equipment records help people find what they need and notice when an item is missing, moved, or recorded incorrectly. They also support work beyond the classroom. The [Center for Internet Security's Control 1](https://www.cisecurity.org/controls/inventory-and-control-of-enterprise-assets) calls for organizations to inventory, track, and correct their asset records so they know which devices need protection. That gives our project a practical connection to cybersecurity: knowing what equipment exists is part of knowing what needs attention.

[NIST's IT Asset Management guide, SP 1800-5](https://csrc.nist.gov/pubs/sp/1800/5/final), explains that asset management improves visibility into what assets an organization has, where they are, and how they are used. Our project addresses the identification and location part of that larger problem. Its value is straightforward: make a useful equipment record easier to reach.

## What the Tool Does

Our Python program reads equipment records and creates an HTML webpage for each asset. Each page shows the asset ID, equipment name or model, type, room, and owning department. Later versions add equipment images and a searchable website directory. A QR label gives someone standing beside the equipment a direct route to its page.

The tool publishes recorded information. It does not automatically discover devices, track equipment as it moves, or report whether a computer is working. Someone still needs to check the equipment and keep the records current. We chose this scope so we could build something understandable and useful with the Python skills we were learning.

## About the Data

The data comes from the lab equipment recorded for this project. The program uses five consistent fields:

| Field | What it tells the user | Example |
| --- | --- | --- |
| `asset_id` | Which individual item the record describes | `KB-009` |
| `asset_name` | The equipment name or model | Corsair K55 |
| `asset_type` | The kind of equipment | Keyboard |
| `location` | The room recorded for the item | JL357 |
| `owner` | The responsible department | Cybersecurity |

We recorded equipment details and the responsible department. The CSV does not include student names, passwords, or account details.

The V1.0 archive contains 74 CSV rows for JL357 and the basic page generator. Photographs, the JL354 inventory, and the finished directory came in later versions. Our instructor approved this CSV-to-HTML implementation.

## How to Run the Starting Version

Extract `AssetTagging(2).zip` and open the `AssetTagging` folder. Keep `main.py` and `assets.csv` together. With Python already installed, open a terminal in that folder and enter:

```text
python main.py
```

The program creates a `docs` folder and saves the asset pages there. Its output begins:

```text
CSV Headers: ['asset_id', 'asset_name', 'asset_type', 'location', 'owner']
Created webpage for PC-001
Created webpage for PC-002
Created webpage for PC-003
```

Open a generated HTML file in a browser to read the record. These instructions are for the original generator. For the completed website and a fresh-download walkthrough, use [USER_GUIDE.md](USER_GUIDE.md).

## What This Milestone Established

This stage gave us a consistent inventory format and a clear purpose for the program. With the record structure in place, we could build the photo-supported pages, labels, and directory around it.

## From the inventory to a keyboard page

![Rows for JL357 computers and keyboards in assets.csv](starting-inventory-csv.png)

**Figure 1. The lab inventory.** KB-001 and KB-002 are both Corsair K55 keyboards in JL357. We gave each one its own row and asset ID so we could tell them apart.

![The CSV reader and five asset fields near the top of main.py](python-generator-overview.png)

**Figure 2. Reading each row.** Near the top of main.py, Python opens assets.csv and reads the column names. That lets us pull the ID, model, type, room, and owner from each row.

![The HTML template and file-saving lines in main.py](python-generator-editor.png)

**Figure 3. Saving a page for each item.** At the bottom of the same script, Python uses the asset ID to name the file it saves. That’s how the row for KB-001 becomes docs/KB-001.html.

![HTML source for KB-001 with a Corsair K55 image reference and the asset details](kb001-html-source.png)

**Figure 4. Adding the keyboard photo.** In the later version of KB-001.html, the image line points to a Corsair K55 photo. Just below it are the details someone can check in the lab, including the room (JL357) and the owner (Cybersecurity).

## Collaboration and AI Use

James T. Jordon and Cameron Shellenbarger collaborated on the project. ChatGPT helped organize and draft this write-up; the descriptions were checked against our supplied Python files and data. Earlier code assistance is documented separately through the course commit disclosures.
