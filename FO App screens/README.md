# FO App screenshot assets

Place the advisory screenshots in this folder so `fo_app_advisory_real_estate.html` can load them on GitHub Pages.

## Required filenames

The HTML currently expects these exact files:

- `all_loads_listing_home_tab_mobile_view.png`
- `trip_details_screen_1.png`
- `trip_details_damage_prevention_bottom_sheet.png`
- `Load_detail_page_screen.png`
- `Load_detail_page_screen_mobile_view.png`
- `profile_tab_mobile_view.png`

GitHub Pages paths are case-sensitive, so the filenames must match exactly unless you also update the matching `src` values in the HTML.

## Add an image

From the repository root, copy each source image into this folder. The helper script renames the file to the exact filename expected by the HTML:

```bash
python scripts/add_image_asset.py home-tab /path/to/home-tab-screenshot.png
python scripts/add_image_asset.py trip-details /path/to/trip-details-screenshot.png
python scripts/add_image_asset.py damage-prevention /path/to/damage-prevention-screenshot.png
python scripts/add_image_asset.py ldp-full /path/to/load-detail-page-screenshot.png
python scripts/add_image_asset.py ldp-bid-bar /path/to/bid-bar-screenshot.png
python scripts/add_image_asset.py profile-tab /path/to/profile-tab-screenshot.png
```

Then verify, commit, and push:

```bash
python scripts/check_image_assets.py
git add "FO App screens"
git commit -m "Add advisory screenshots"
git push
```
