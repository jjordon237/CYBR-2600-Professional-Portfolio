---
layout: default
title: "Milestone 3: Making the Asset Directory Usable"
---

# Milestone 3: Making the Asset Directory Usable

**Project:** Python Asset Tagging and Lab Asset Directory  
**Contributors:** James T. Jordon and Cameron Shellenbarger  
**Development stages:** V2.0 photographs and asset pages; V3.0 combined rooms and portfolio directories

## From the First QR Tags to a Two-Room Directory

November 30 was the only day I worked remotely. Cameron added the pictures to the JL357 pages and tagged the equipment in the room. He used TinyURL to shorten each page link and his Nelco tag printer to fit a small QR code beside the asset ID and room. I appreciated him taking care of the hands-on work that day.

On December 4, Cameron and I were back in the lab together. We finished the code, recorded the equipment in JL354, and built and deployed its asset pages with pictures of the corresponding models.

## Keeping the Data Editable

The equipment information is stored in CSV files with the same five fields used by the generator. That means a person updating the inventory can work with rows and columns in Excel or Google Sheets instead of entering every equipment record directly into Python code.

The updated JL354 generator matches the equipment model to an image filename. It trims surrounding spaces and converts the model name to lowercase before checking the supported models. That makes the image selection more forgiving when capitalization or extra spaces differ. The generated page then displays the image with the equipment name as its alternative text.

The website uses generated HTML records. Editing a CSV is the start of an update; the corresponding pages and directory also have to be refreshed before that change appears online. The [user guide](USER_GUIDE.md) separates everyday viewing from those maintenance steps.

## What Changed Across the Versions

| Version | Main change | Why it helped |
| --- | --- | --- |
| V1.0 | Inventory data and a basic page generator | Established a consistent record for each asset |
| V2.0 | Equipment images and expanded JL354 photo-supported pages | Made it easier to recognize the equipment described by a record |
| V3.0 | Both rooms in working portfolio directories | Gave users one place to search, preview records, and open direct links |

## Using the Finished Directory

Cameron built the first searchable directory on his portfolio. We refined it together, and he helped me add our shared project files to my portfolio. By December 10, both copies covered JL354 and JL357. Visitors can search by asset ID, equipment name, type, room, or owner. Typing `JL354` narrows the list to that room. Typing part of a model name narrows it to matching records. The search ignores letter case and spaces at the beginning or end of the query. Clearing the search brings the full list back.

Each row has three useful actions. **Preview** opens the record inside the directory page. **Open page** opens the individual asset webpage. **Copy link** copies that record's full URL so it can be used for a QR label. If the browser blocks automatic copying, the page provides a field where the link can be selected and copied manually.

Our approved implementation uses these browser controls to find and open records. The search matches text in the directory; it does not interpret conversational questions or calculate class-readiness shortages. For example, use `chair` to find chair records rather than expecting a calculated answer to “How many chairs are ready for a class?”

![The combined directory with its search field, asset records, and page controls](searchable-inventory.png)

*Figure 1. The V3.0 directory displays 157 asset pages and provides search, preview, open-page, and copy-link controls.*

## Validation and Results

Our final project tests passed. The checks below describe additional verification of the retained website files and screenshots.

| Check | Expected result | Evidence or actual result |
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

## Physical Labels and Mobile Use

The printed ID and room are readable without a phone. Scanning an installed tag in either room opens the matching asset page on Cameron’s site. The page shows the make or model, location, and owning department. Our photographs show labels on a JL357 mouse, keyboard, monitor, and PC, along with printed JL354 keyboard labels. The phone screenshot shows the `KB-009` record with its Corsair K55 image and JL357 information. These examples show both the equipment-labeling work and the mobile record view.

![Printed JL354 keyboard labels beside lab equipment](jl354-keyboard-labels.jpeg)

*Figure 2. Printed labels for KB-001, KB-002, and KB-003 include the room JL354 and a QR code for each record.*

## User Test

The project was built and tested collaboratively by James Jordon and Cameron Shellenbarger. A separate classmate's three-task observation and their specific feedback are not contained in the supplied archives. That observation should be attached from the actual session rather than attributed to Cameron, who helped write the project. The private completion record included with these write-ups provides a place to transcribe that evidence.

## What This Stage Taught Us

Making the pages easier to use required more than adding pictures. We had to think about how someone gets to the directory, how they find the right record, and how they tell that the page describes the equipment in front of them. The preview and direct-link options give users a choice, while the ID and room on each label keep the physical item connected to the correct record.

## Attribution and AI Use

Cameron supplied the shared site kit for the directory and file library, and we used AI to help integrate it into the website. We also used AI to give downloaded model pictures a white background. ChatGPT helped draft this write-up and check its descriptions against our project files.
