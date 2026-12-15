---
layout: default
title: "Milestone 2: Core Feature and Validation"
---

# Milestone 2: Core Feature and Validation

**Project:** Python Asset Tagging and Lab Asset Directory

**Contributors:** James T. Jordon and Cameron Shellenbarger

**Development stage:** V1.0, the starting CSV-to-HTML generator

**Documentation assistance:** ChatGPT helped check this write-up and sample run against the unchanged program. Earlier code assistance belongs in the original commit disclosures.

## Building the Core Feature

On November 23, Cameron and I stayed in the lab until 6:00 p.m. to finish Milestone 2. We started with the CSV. Cameron went from one piece of equipment to the next and called out the make and model. I entered each one in our JL357 inventory under its asset ID. Then we sat down together to work on the Python code.

Our core feature turns one inventory row into one readable asset page. Once the equipment information is entered, Python handles the repetitive work of building the pages. That let us spend more time checking the information instead of writing the same HTML layout for every keyboard, mouse, monitor, and PC make and model.

![JL357 CSV rows showing individual PC identifiers and model names](m2-jl357-inventory.png)

**Figure 1. Taking inventory in JL357.** The first rows list several Alienware Aurora R8 computers in JL357. They share a make and model, but each has its own asset ID. That let us keep track of which PC we were recording.

## V1.0 Potential Capabilities

V1.0 established the two very important steps: proof-of-concept and data-to-page process. Running the program produced basic records with the same fields and layout, but it was still the first stage of the project. It had no equipment photographs and was not yet the finished, hosted directory that we built later.

The starting program uses csv.DictReader to read the column names and access each row by its field names. It takes the asset ID, name, type, location, and owner, places those values into an HTML template, and saves the result in the docs folder. The filename comes from the asset ID, so PC-001 becomes PC-001.html.

The program also uses pathlib.Path to work with files and folders. It creates the output folder if needed and prints a message for each record it processes. The HTML includes a viewport setting for smaller screens, and displayed values pass through html.escape so characters in a record are treated as text in the page.

For example, the early JL357 inventory includes an Alienware Aurora R8 computer under PC-001. Running the generator creates a page with that ID, the computer model, the PC type, JL357 as its location, and Cybersecurity as its owner. The user sees a readable equipment record instead of a raw CSV row.

![Python HTML template and the line that saves each file using its asset ID](m2-page-template.png)

**Figure 2. How a row becomes a webpage.** We used the same HTML layout for every item and let Python fill in the details from its row. The line near the bottom saves the page under the asset ID, which is how PC-001 gets its own file.

## Original Classroom Test Record

On November 16, 2026, we were trying to turn the JL357 inventory into asset pages. We already had assets.csv open in VS Code. The first run stopped at the owner field. A few minutes later, we could watch Python work through the PC records in the terminal.

| What we ran | Expected result | What we saw | Pass or fail |
| --- | --- | --- | --- |
| Nov. 16 — Run main.py with the JL357 inventory. | Read the owner field and use it on the asset page. | The terminal stopped at asset["owner"] with KeyError: 'owner'. | Fail |
| Nov. 16 — Run main.py again from the AssetTagging folder. | Read all five column names and save a page for each PC as it is processed. | The terminal printed asset_id, asset_name, asset_type, location, and owner. It then reported “Created webpage for PC-001” through “Created webpage for PC-010”. | Pass for the 10 PC records shown |
| Nov. 23 — Run the generator with the JL357 inventory after working on the code together. | Turn the inventory rows into HTML asset pages. | The run produced HTML files from our inventory. That gave us a working version we could start adding pictures to. | Pass |

### Sources for the classroom runs

- **First run.** Screenshot 2026-11-16 172404.png shows the CSV header. The 172411.png and 172415.png screenshots from the same date show the Python code and the error.
- **Retry.** Screenshot 2026-11-16 172649.png shows the five headers and ten creation messages in one run.

After the November 16 retry, I wrote, “It worked!” The screenshots show the result. They don’t show which edit cleared the error.

**November 23 lab session.** I remember this run because getting the HTML files changed how we split up the work. I started looking for equipment pictures, and Cameron kept working on the code.

## Validation Results

The archived generator produced 73 pages from 74 rows when we reran it on December 11. The Dell MS116T1 and the Zowie S2 both used MI-014, so the Zowie page overwrote the Dell page. The later JL357 CSV lists the Dell as MI-016 and the Zowie as MI-014.

These ten checks document the December 11 rerun of the archived generator.

| Check or input | Expected result | Actual result | Result |
| --- | --- | --- | --- |
| Run python main.py with the supplied CSV | Program finishes and prints creation messages | Completed with exit code 0 | Pass |
| Read the CSV header | Recognize the five inventory fields | All five fields were recognized | Pass |
| Start without an output folder in the review copy | Create docs | Folder was created | Pass |
| Process PC-001 | Create its asset page | PC-001.html was created | Pass |
| Read the PC-001 record | Show Alienware Aurora R8 | Model appears in the generated page | Pass |
| Check the equipment type | Show PC | PC appears in the generated page | Pass |
| Check the room | Show JL357 | JL357 appears in the generated page | Pass |
| Check the department | Show Cybersecurity | Department appears in the generated page | Pass |
| Inspect page structure | Include HTML, UTF-8, and viewport metadata | Required elements are present | Pass |
| Compare row count with unique output filenames | One unique page for each row | 74 rows produced 73 files because MI-014 repeats | Known V1.0 limitation |

## What We Learned from the Limitation

The duplicate ID was a very important lesson as to what would occur when two tags have the same ID by accident. This issue showed why identifiers matter: they control the filenames. Two records with the same ID write to the same page. Comparing inventory rows with generated files revealed something that opening a few pages could miss.

For JL354, filenames such as 354-KB-001.html distinguish the room's records from JL357. IDs must also stay unique within each room and stable once printed QR labels point to their pages.

## How This Led to V2.0

Once we had the HTML pages, I searched online for pictures of the equipment models while Cameron fixed and updated the code. We downloaded the pictures and used AI to give them a white background. On November 30, Cameron added the finished images to the JL357 pages. [Milestone 3](MILESTONE_3_Client_Usability.md) explains those changes and the later directory integration.

![Printed MO-007 tag with room JL357 and a QR code on a monitor](m2-monitor-tag.jpeg)

**Figure 3. The label on monitor MO-007.** Cameron shortened the page link with TinyURL and used his Nelco printer to put the QR code, ID, and room on the tag. Someone standing in JL357 can read the tag or scan it to look up the monitor.

![CH-001 asset page showing the RS Gaming chair photo, room JL354 and Cybersecurity owner](individual-asset-page.png)

**Figure 4. A picture for chair CH-001.** In the JL354 generator, we matched the model name “RS Gaming” to the file RS-Gaming.png. That puts the model photo above the chair’s details when someone opens its page.
