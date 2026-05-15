#!/usr/bin/env python3
"""Copy an advisory screenshot into the repository with the expected filename."""

import argparse
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
IMAGE_DIR = REPO_ROOT / "FO App screens"

ASSETS = {
    "home-tab": "all_loads_listing_home_tab_mobile_view.png",
    "trip-details": "trip_details_screen_1.png",
    "damage-prevention": "trip_details_damage_prevention_bottom_sheet.png",
    "ldp-full": "Load_detail_page_screen.png",
    "ldp-bid-bar": "Load_detail_page_screen_mobile_view.png",
    "profile-tab": "profile_tab_mobile_view.png",
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Copy a local screenshot into FO App screens/ with the filename the HTML expects."
    )
    parser.add_argument(
        "slot",
        choices=sorted(ASSETS),
        help="Which advisory screenshot slot this image should fill.",
    )
    parser.add_argument(
        "source",
        type=Path,
        help="Path to the source image on your machine.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    source = args.source.expanduser().resolve()
    if not source.is_file():
        raise SystemExit(f"Source image does not exist or is not a file: {source}")

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    destination = IMAGE_DIR / ASSETS[args.slot]
    shutil.copy2(source, destination)
    print(f"Copied {source} -> {destination.relative_to(REPO_ROOT)}")
    print("Next run: python scripts/check_image_assets.py")


if __name__ == "__main__":
    main()
