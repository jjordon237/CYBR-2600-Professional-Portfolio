"""Refresh the directory and file index from the files in this folder."""
from pathlib import Path

from scripts.build_asset_tagging import build_asset_tagging
from scripts.build_content import build


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    build_asset_tagging(root)
    build(root)
