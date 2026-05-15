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

From the repository root, copy each source image into this folder:

```bash
cp /path/to/all_loads_listing_home_tab_mobile_view.png "FO App screens/all_loads_listing_home_tab_mobile_view.png"
```

Then verify, commit, and push:

```bash
python scripts/check_image_assets.py
git add "FO App screens"
git commit -m "Add advisory screenshots"
git push
```
