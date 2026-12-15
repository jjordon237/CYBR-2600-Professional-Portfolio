---
layout: default
title: "Lab Asset Directory: User Guide"
---

# Lab Asset Directory: User Guide

The Lab Asset Directory helps you find and identify equipment recorded for rooms JL354 and JL357. You can search the directory, open an equipment page, and use its direct link for a QR label. Each record shows an asset ID, equipment name, type, room, and owning department; records with a supplied image also show that image.

## Open the Directory Online

Open the [Lab Asset Directory](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/index.html) in your browser. You can also choose **Asset Directory** from the portfolio navigation. Everyday viewing does not require Python.

## Open a Fresh Download on Your Computer

Use a complete download of the portfolio project, keeping its folders together. These steps assume Python is already installed.

1. Download the project from its GitHub Release, or use **Code → Download ZIP** from the [repository](https://github.com/jjordon237/CYBR-2600-Professional-Portfolio) while preparing the release. A repository download is not proof of testing the final release tag.
2. Extract the ZIP. Open the extracted project folder that contains the `asset-tagging` folder.
3. Open a terminal in that project folder. On Windows, you can open the folder in File Explorer, type `powershell` in the address bar, and press Enter.
4. Enter `python -m http.server 8000 --bind 127.0.0.1`. If your Windows computer uses the Python launcher instead, enter `py -m http.server 8000 --bind 127.0.0.1`.
5. Leave that terminal open. Open your browser and enter `http://127.0.0.1:8000/asset-tagging/index.html`.
6. Follow the search and record steps below. When you finish, return to the terminal and press Ctrl+C to stop the local server.

The local server lets the browser open the directory and file-library resources from the downloaded folder. This command serves existing pages; it does not regenerate equipment pages from CSV data. A phone cannot use another computer's `127.0.0.1` address, so use the hosted page for a phone or a printed QR label.

## Find an Asset

Use the **Find an asset** search field. Search by asset ID, equipment name, type, room, or owner. Try `JL354` to see that room's records or `Corsair` to find records with that model name. Capital letters and spaces before or after the search do not matter. Clear the field to return to the full list.

Use a word or identifier from a record. This is a text search, so `chair` finds chair records; the full question “How many chairs are in JL354?” is not interpreted as a quantity calculation. If nothing matches, shorten the search or use the room name.

## Preview or Open a Record

Choose **Preview** beside an asset to display its page above the table. Choose **Open page** to open the record in a separate tab. For example, the [KB-009 keyboard page](https://jjordon237.github.io/CYBR-2600-Professional-Portfolio/asset-tagging/content/coursework/AssetTagging/docs/KB-009.html) shows Corsair K55, Keyboard, JL357, and Cybersecurity.

Read the asset ID and room as well as the equipment picture. Some items share the same model image, so the picture alone does not identify an individual item.

## Use a QR Label

To use a label in JL354 or JL357, open your phone’s camera, point it at the QR code, and tap the link. The asset page opens on Cameron Shellenbarger’s site. You can also search for the same asset in James Jordon’s portfolio directory. Compare the page's ID and room with the printed label.

For a replacement label that points to the same site as the installed tags, open Cameron’s hosted directory and choose **Copy link** beside the correct asset. The button copies a link from whichever portfolio you’re viewing. Paste it into your label-printing workflow, using your established link shortener if needed. Print the asset ID and room alongside the QR code, then check that the printed code opens the intended page. If automatic copying is blocked, select and copy the URL shown by the directory's fallback field.

Use a hosted URL in a physical label. A local preview address works only on the computer running that preview. Keep an existing record's filename and folder unchanged when updating its information so that its printed QR link continues to work.

## View the Project Files

Choose **View code & project files** or **File Library** to browse the CSV files, Python programs, images, and asset pages. You can read the equipment records without opening or changing any Python code.

## Update the Inventory Data

These steps are for the person maintaining the project. Make a backup before changing the inventory.

1. Find the room's CSV inside `asset-tagging/content/coursework/AssetTagging/`. The saved JL357 file is `Version 1/assets.csv`; the saved JL354 file is `Version 2/assets354.csv`.
2. Open the CSV in Excel or Google Sheets. Keep the header names exactly as written: `asset_id`, `asset_name`, `asset_type`, `location`, and `owner`.
3. To add an item, add one row with a new ID that is not already used in that room. To change an item, update its existing row. To remove an item, remove the row after confirming the equipment's status. Preserve existing IDs for items that remain in service.
4. Save or download the file as CSV UTF-8. Confirm that the extension is `.csv`, not `.xlsx`.
5. Have the project maintainer update or regenerate the matching HTML record and check any image reference. The saved JL354 generator contains an input path and output path that must point to the maintainer's actual folders before it runs. The public copy uses `C:\PATH_TO_PROJECT` as a placeholder. The starting JL357 generator does not add the later photographs, so it should not overwrite the finished photo-supported pages without preserving those changes.
6. From the project root, run `python asset-tagging/rebuild.py` after the HTML records are ready. This refreshes the directory and file index from the existing files; it does not generate pages from CSV rows.
7. Check the edited record and its link, then publish the reviewed changes through the repository's normal workflow. Test the existing physical label again if its destination was affected.

The saved CSV files and current HTML collection are different snapshots. Before a full rebuild, check the three additional JL354 pages and the HP Z22M/Z22N monitor-name difference described in [Milestone 4](MILESTONE_4_Final_Release_and_Handoff.md). Changing only the CSV does not immediately change the website.

## If Something Goes Wrong

| Problem | What to try |
| --- | --- |
| The search has no results | Clear it and try the room, asset ID, or a shorter model name |
| A picture is missing | Keep the record's `images` folder in place; ask the maintainer to check the exact image filename |
| Copy link does not copy automatically | Use the manual-copy field shown by the directory |
| The local page will not open | Check that the terminal is still running and that you started it in the folder containing `asset-tagging` |
| Python is not recognized | Try `py` on Windows, or use the hosted directory and ask the local IT contact to check Python |
| Port 8000 is already in use | Start the command with port 8001 and use the same port in the browser address |
| A QR code opens the wrong or missing page | Compare the printed ID with the record and have the maintainer check its stored URL |
| The CSV was edited but the website is unchanged | Update the matching HTML record, rebuild the directory, and publish the changes |

## What the Tool Cannot Do

The directory shows saved records. It cannot detect that equipment moved, measure its condition, calculate room readiness, or update itself after a spreadsheet edit. Treat a questionable location or model as a reason to check the equipment and correct the record.

**Project contributors:** James T. Jordon and Cameron Shellenbarger.
