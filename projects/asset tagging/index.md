---
layout: default
title: "QR Asset Inventory System"
---

---
layout: default
title: "Python Asset Tagging and Lab Asset Directory"
permalink: "/projects/asset tagging/index.html"
---

# Python Asset Tagging and Lab Asset Directory

Cameron Shellenbarger and James T. Jordon built this project to make equipment records easier to find in Hocking College's cybersecurity labs, JL354 and JL357. We wrote a Python program that turns each inventory row into an asset page. Cameron built the first searchable directory on his portfolio. We refined it together, and he helped me add our shared project files to my portfolio. Staff can search either copy. The QR tags in both labs open the matching asset page on Cameron’s site.

**Project status:** V3.0 directory working on both contributors' portfolios, with project tests reported successful by the team. The instructor approved the CSV-to-HTML approach for the course project.

- [Open the Lab Asset Directory](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/index.html)
- [Read the user guide](USER_GUIDE.md)
- [Browse the photographs and screenshots](IMAGE_INDEX.md)
- [Read the release notes](RELEASE_NOTES.md)
- [Browse code and project files](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/files.html?folder=coursework%2FAssetTagging)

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

## Development Record

| Write-up | Focus |
| --- | --- |
| [Milestone 1](MILESTONE_1_Project_Brief_and_Data.md) | Client problem, source-backed purpose, starting data, and how to run V1.0 |
| [Milestone 2](MILESTONE_2_Core_Feature_and_Validation.md) | Python page generation, sample behavior, and the early identifier limitation |
| [Milestone 3](MILESTONE_3_Client_Usability.md) | Photographs, both-room directory, browser controls, and validation |
| [Milestone 4](MILESTONE_4_Final_Release_and_Handoff.md) | Final handoff, reflection, maintenance, and portfolio entry |

The course combines Milestones 1 and 2 in one assignment. They are separate write-ups here so the project brief and core-feature explanation are easy to find. [Prepared release notes](RELEASE_NOTES.md) are included for the assignment's required `v1.0` release.

## Version History

| Development version | What changed |
| --- | --- |
| V1.0 | Starting inventory and basic CSV-to-HTML generator, before the completed photo-supported pages and directory |
| V2.0 | On November 30, Cameron added the JL357 pictures and tagged the room using TinyURL and his Nelco printer. On December 4, we finished the code together, inventoried JL354, and deployed its pages with model pictures. |
| V3.0 | We finished tagging JL354 on December 10. By then, visitors could search both rooms from either portfolio. |

## Test Results

The [original classroom test record](MILESTONE_2_Core_Feature_and_Validation.md#original-classroom-test-record) covers the November 16 owner-field error and retry, followed by the November 23 lab session when we ran the generator and got the HTML pages.

The original V1.0 generator was run unchanged during the December 11 documentation review. These checks record that review and distinguish the early identifier limitation from the completed V3.0 directory.

| Check or input |Expected result | Actual result | Result |
| --- | --- | --- | --- |
| Run `python main.py` with the supplied CSV | Program finishes and prints creation messages | Completed with exit code 0 | Pass |
| Read the CSV header | Recognize the five inventory fields | All five fields were recognized | Pass |
| Start without an output folder in the review copy | Create `docs` | Folder was created | Pass |
| Process `PC-001` | Create its asset page | `PC-001.html` was created | Pass |
| Read the `PC-001` record | Show Alienware Aurora R8 | Model appears in the generated page | Pass |
| Check the equipment type | Show PC | PC appears in the generated page | Pass |
| Check the room | Show JL357 | JL357 appears in the generated page | Pass |
| Check the department | Show Cybersecurity | Department appears in the generated page | Pass |
| Inspect page structure | Include HTML, UTF-8, and viewport metadata | Required elements are present | Pass |
| Compare row count with unique output filenames | One unique page for each row | 74 rows produced 73 files because `MI-014` repeats | Known V1.0 limitation |

### V3.0 Directory Verification

The team reported successful final project tests. File and screenshot verification supports the following implementation checks.

| Check | Expected result |Evidence or actual result |
| --- | --- | --- |
| Directory coverage | Include both rooms | 82 JL354 pages and 75 JL357 pages are indexed |
| Directory total | Show the combined page count | 157 appears in the directory and screenshot |
| Asset links | Point to supplied pages | All directory asset targets resolve in the supplied files |
| Image paths | Point to supplied image files when an image is referenced | No missing local image references were found in the 157 pages |
| Room lookup | Search room text | Room is one of the five searchable columns |
| Asset/model lookup | Search identifiers and equipment names | Both columns are included in the search |
| Letter case | Treat uppercase and lowercase alike | The search lowercases the query and row text |
| Extra spaces | Ignore leading and trailing spaces | The query is trimmed before matching |
| No matches | Explain that nothing matched | A no-results message is included |
| Clear search | Restore all records | Empty text matches every row in the search logic |
| Preview | Show the selected asset page | Preview controls and an embedded asset page appear in the screenshots |
| Direct record display | Show the image and equipment details | The `354-CH-001` screenshot shows the chair image, model, type, room, and department |

## User Test

The project was built and tested collaboratively by James Jordon and Cameron Shellenbarger. A separate classmate's three-task observation and their specific feedback are not contained in the supplied archives. That observation should be attached from the actual session rather than attributed to Cameron, who helped write the project. The private completion record included with these write-ups provides a place to transcribe that evidence.

## Service Learning Reflection

This project addresses a practical need for people who use and maintain shared equipment. An instructor or lab worker should be able to identify an item and reach its record without knowing how the program was written. Building the labels and directory made us think about that experience from the user's side: a recognizable item, a readable label, a direct link, and useful information once the page opens.

The work connects directly to IT support and cybersecurity asset management. Consistent identifiers, accurate locations, working references, and clear handoff instructions all matter when someone else depends on your records. We also learned that a successful webpage and a current inventory are separate responsibilities. The software can display a record correctly while the underlying equipment information still needs a physical check.

## Attribution and AI Use

James T. Jordon and Cameron Shellenbarger collaborated on the project. James found equipment-model pictures online. The team used AI to give the downloaded images a white background before adding them to the HTML pages. Cameron supplied the shared directory and file-library site kit, with AI-assisted website integration. ChatGPT assisted with this documentation, which was checked against the supplied archives, Python files, CSV data, screenshots, and photographs. The milestone write-ups distinguish file-based verification from team-reported tests and do not supply invented user feedback or GitHub workflow history.

## Adding These Documents to the Repository

Keep the Markdown files and their accompanying images together in the project folder so the photos display correctly. Use this README in the asset-tagging project documentation folder; it is not intended to replace the portfolio's top-level homepage. The Word copies are editable companion documents. Blackboard asks for repository, pull-request, Release, and Playbook links as applicable, rather than uploaded PDF or ZIP submissions.
