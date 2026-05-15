#!/usr/bin/env python3
"""Report image assets referenced by the advisory HTML.

Use this before deploying to GitHub Pages to confirm that every `<img src="...">`
reference in the HTML has a matching committed file in the repository.
"""

from html.parser import HTMLParser
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = REPO_ROOT / "fo_app_advisory_real_estate.html"


class ImageSourceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sources = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "img":
            return

        attributes = dict(attrs)
        source = attributes.get("src")
        if source:
            self.sources.append(source)


def main():
    parser = ImageSourceParser()
    parser.feed(HTML_FILE.read_text(encoding="utf-8"))

    if not parser.sources:
        print(f"No image references found in {HTML_FILE.relative_to(REPO_ROOT)}.")
        return

    missing = []
    print("Image asset check:")
    for source in parser.sources:
        asset_path = REPO_ROOT / source
        if asset_path.exists():
            print(f"  OK      {source}")
        else:
            print(f"  MISSING {source}")
            missing.append(source)

    if missing:
        print("\nAdd the missing files at the paths above, then run:")
        print('  git add "FO App screens"')
        print('  git commit -m "Add advisory screenshots"')
        raise SystemExit(1)

    print("\nAll referenced image assets are present.")


if __name__ == "__main__":
    main()
