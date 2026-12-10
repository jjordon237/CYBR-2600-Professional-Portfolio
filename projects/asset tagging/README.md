# Python Asset Tagging and Inventory Management

A collaborative Python project for documenting and identifying equipment in the Hocking College cybersecurity laboratories. The prototype transforms structured inventory records into individual, mobile-friendly HTML asset pages, providing a foundation for QR-code-based equipment identification.

**Project status:** Working webpage-generation prototype; inventory reconciliation and deployment preparation in progress.

## Project Overview

Lab equipment needs consistent identification and accessible inventory information. This project explores how Python automation and standardized asset records can reduce repetitive documentation work and make equipment information easier to retrieve.

The project covers two laboratories, JL354 and JL357, in John Light Hall. It was developed as part of Python Essentials coursework by James T. Jordon and Cameron Shellenbarger.

## Implemented Features

- CSV ingestion using Python's standard-library `csv.DictReader`.
- Automated generation of an HTML page for each record in the supplied JL354 CSV.
- Asset pages displaying an identifier, equipment name/model, asset type, location and owning department.
- Model-based image selection, where supported by the generator and available image files.
- HTML escaping for displayed record values and responsive page formatting.
- Room-specific filenames for generated JL354 pages to help distinguish asset IDs across labs.

## Inventory Coverage

The following counts describe the supplied final archive plus the corrected JL357 archive. They are counts of existing HTML records, not independently verified physical quantities.

| Equipment type | JL354 | JL357 | Total |
| --- | ---: | ---: | ---: |
| PCs | 14 | 19 | 33 |
| Monitors | 20 | 21 | 41 |
| Keyboards | 12 | 18 | 30 |
| Mice | 13 | 17 | 30 |
| Chairs | 20 | 0 | 20 |
| **Total** | **79** | **75** | **154** |

The final archive currently contains 145 HTML pages. The corrected JL357 archive supplies nine additional monitor pages, bringing the combined collection to 154 after integration. The JL354 CSV contains 79 records with distinct asset IDs. The chair allocation remains subject to reconciliation against the approved audit.

## Technologies

- Python 3 (`csv`, `pathlib`, `html`)
- CSV structured data
- HTML5 and CSS
- PNG and JPEG equipment images
- Git and GitHub for project version control

## Data Structure

The supplied CSV uses these fields:

| Field | Description |
| --- | --- |
| `asset_id` | Equipment identifier within the inventory |
| `asset_name` | Equipment name or model |
| `asset_type` | Equipment classification |
| `location` | Laboratory or room |
| `owner` | Owning department |

## Current Project Files

The following describes the supplied combined archive, rather than assuming a published repository layout:

- `Py and CSV/assetsv2.py` — JL354 CSV-to-HTML generator.
- `Py and CSV/assets354.csv` — JL354 asset data.
- `images/` — equipment reference images.
- `*.html` — existing individual asset pages at the archive root.
- `357-CORRECTED.zip` — separate corrected JL357 page collection to integrate into the combined project.

## Viewing and Running the Prototype

To view the existing prototype, extract the archive, keep the HTML pages alongside the `images/` folder, and open an HTML page in a browser. No web server is necessary for this local preview.

To regenerate the JL354 pages, Python 3 is required. The current `assetsv2.py` uses machine-specific absolute paths for its input CSV and output files. Before running on another computer, update those paths to the actual CSV and an existing output directory, and place the image folder alongside the generated pages. From the directory containing the script, run:

```bash
python assetsv2.py
```

The script prints a creation message for each processed record. Portable project-relative paths and a consistent repository layout are planned improvements; a clean-clone execution has not yet been verified.

## Validation and Known Limitations

Archive inspection confirmed that the supplied JL354 CSV contains 79 distinct asset IDs and that the corrected JL357 archive contains 75 HTML pages. Existing image references in the supplied archives resolve to included files. Eleven JL357 monitor pages currently have no image reference.

- The corrected JL357 pages still need to be integrated into the combined project.
- The combined archive does not include a JL357 source CSV or a verified interactive inventory search program.
- Asset quantities and chair locations require confirmation against the approved physical audit.
- Global asset ID uniqueness across rooms, portable execution, QR scanning and hosted deployment have not been verified.
- The prototype is not a live database, endpoint monitoring system or automated discovery tool.

## Development Roadmap

- Reconcile the two laboratory inventories and preserve stable asset identifiers.
- Integrate the corrected JL357 pages and source data.
- Complete and test interactive inventory lookup and quantity reporting.
- Replace machine-specific paths with portable paths and establish a reproducible folder structure.
- Prepare stable hosted asset URLs and validate QR-code labels against their intended records.
- Review all materials for authorization and sensitive information before public publication.

## Cybersecurity and IT Relevance

This project demonstrates foundational asset inventory practices, structured data handling, repeatable documentation workflows and the importance of accurate identifiers. These are relevant to IT operations and cybersecurity asset management. The prototype does not establish compliance with any security standard.

## Contributors

- **James T. Jordon** — project contributor
- **Cameron Shellenbarger** — project contributor

Hocking College — Python Essentials, Fall 2026.

## Documentation Note

This portfolio overview was drafted with ChatGPT Edu from the supplied project archives. Contributors should verify the descriptions and counts against the final repository and approved inventory before publication. Course submissions, testing records and commit disclosures should follow the instructor's separate academic requirements.
