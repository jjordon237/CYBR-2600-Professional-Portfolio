"""Portfolio presentation only. Refresh inline CSS from the two theme source files."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]

def apply(path, marker, css):
    text = path.read_text(encoding="utf-8")
    block = f'<style id="{marker}">\n{css}\n</style>'
    pattern = rf'<style id="{marker}">.*?</style>'
    if re.search(pattern, text, flags=re.S):
        result = re.sub(pattern, lambda _: block, text, count=1, flags=re.S)
    else:
        result = re.sub(r'</head\s*>', lambda m: block + "\n" + m.group(), text, count=1, flags=re.I)
    if result != text:
        path.write_text(result, encoding="utf-8")

if __name__ == "__main__":
    css = (root / "assets/css/portfolio-theme.css").read_text(encoding="utf-8")
    for name in ("index.html", "files.html", "scripts/asset-tagging-template.html"):
        apply(root / name, "portfolio-theme", css)
    css = (root / "assets/css/asset-record-theme.css").read_text(encoding="utf-8")
    for page in (root / "content/coursework/AssetTagging/docs").glob("*.html"):
        apply(page, "asset-record-theme", css)
    print("Portfolio visual styles refreshed. Run python asset-tagging/rebuild.py to refresh the file index.")
