# FO App advisory GitHub Pages site

This repository is configured to publish the advisory HTML file with GitHub Pages.
The root `index.html` redirects visitors to `fo_app_advisory_real_estate.html`.

## Deploying with GitHub Pages

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Push to `main`, `master`, or `work`, or run the **Deploy GitHub Pages** workflow manually from the **Actions** tab.

The workflow copies the repository's static files into the Pages artifact, so HTML, CSS, JavaScript, and image files committed to the repo are published together.

## Adding images

The advisory page currently references screenshots in the `FO App screens/` folder. To make those images appear on GitHub Pages, add image files to that folder with the exact filenames used by the HTML, then commit and push them.

Current expected image files:

- `FO App screens/all_loads_listing_home_tab_mobile_view.png`
- `FO App screens/trip_details_screen_1.png`
- `FO App screens/trip_details_damage_prevention_bottom_sheet.png`
- `FO App screens/Load_detail_page_screen.png`
- `FO App screens/Load_detail_page_screen_mobile_view.png`
- `FO App screens/profile_tab_mobile_view.png`

To add the screenshots that are already referenced by the HTML:

1. Save each screenshot with the exact filename listed above.
2. Copy each file into `FO App screens/`.
3. Run the image checker to confirm the HTML paths resolve.
4. Commit and push the images so GitHub Pages can publish them.

```bash
cp /path/to/all_loads_listing_home_tab_mobile_view.png "FO App screens/all_loads_listing_home_tab_mobile_view.png"
python scripts/check_image_assets.py
git add "FO App screens"
git commit -m "Add advisory screenshots"
git push
```

Then reference any new image from HTML with a relative path:

```html
<img src="FO App screens/example.png" alt="Describe the screenshot">
```

For new images, prefer lowercase filenames without spaces, such as `fo-app-screens/home-tab.png`, to make URLs easier to type and maintain. Existing filenames with spaces or capitals will still work as long as the HTML path matches exactly.
