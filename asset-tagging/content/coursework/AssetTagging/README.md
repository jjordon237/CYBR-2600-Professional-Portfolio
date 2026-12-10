# Asset Tagging

This project catalogs equipment in rooms JL354 and JL357. Each asset has its own HTML page with its name, type, location, and owner. The directory searches those fields and the asset ID. Its **Copy link** button copies the individual record’s URL for a QR label.

## Project files

| Folder | Contents |
| --- | --- |
| `docs/` | Individual asset webpages |
| `docs/images/` | Equipment photos referenced by the webpages |
| `Version 1/` | First inventory CSV and Python page generator |
| `Version 2/` | JL354 inventory CSV and updated generator |

The [JL354 inventory](Version%202/assets354.csv) and [page generator](Version%202/assetsv2.py) are available in the file library. For a finished example, open the [354-CH-001 chair record](docs/354-CH-001.html).


## Attribution and data status

Collaborative academic project: James Jordon and Cameron Shellenbarger. The searchable web directory and file library are adapted from Cameron's supplied AI-assisted site kit; portfolio integration and documentation were AI-assisted. These website components are separate from the original course Python programs. The original JL354 script's workstation-specific directory was replaced with a placeholder for public display; configure its paths before use.

The directory indexes 157 supplied HTML pages (82 JL354, 75 JL357). The two source CSVs contain 154 records. Three JL354 pages (354-KB-013, 354-TV-001 and 354-TV-002) are not in the supplied CSVs. JL357 MO-001 through MO-010 list HP Z22N in HTML and HP Z22M in CSV. Chair room allocation also differs from an earlier inventory. Reconcile these against the approved physical audit before treating the inventory as authoritative. No physical QR scans or live deployment are claimed.
