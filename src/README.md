# Source

Sly Weather is one HTML file; this folder holds the parts it is built from.

| Path | What |
|---|---|
| `app_template.html` | The app: CSS, HTML and JavaScript, with `{{PLACEHOLDERS}}` for the embedded assets. |
| `build.py` | Fills the placeholders and writes `../sly-weather.html` and `../site/weather/index.html`. Run `python3 src/build.py`. |
| `data/` | Map data for the Netherlands: municipalities and provinces (CBS/Kadaster), places and districts (GeoNames, OSM, 4pp), PC4 postcode centroids (4pp), roads and rivers (OpenStreetMap, stored as polyline text). |
| `fonts/` | Manrope and Space Mono (OFL), inlined as base64. |
| `libs/` | Leaflet 1.9.4 (BSD-2), inlined. |
| `make_icon.py` | Draws the icon (cloud, rain, sun) and writes `icon-tab.png` (64 px, browser tab) and `icon-touch.png` (180 px, phone shortcut) here, plus the four icon files of the installed app in `../site/weather/`. Needs Pillow. Run it only when the drawing changes. |
| `icon-tab.png`, `icon-touch.png` | The icon, inlined by `build.py` as data URLs. |
| `brand.svg` | The Sly Solutions mark used in the footer. |
| `radar_ijking.py` | Calibration of the Buienradar image corners against the province outlines. |

Questions or ideas: open an issue at https://github.com/SlySolutions/weather/issues or visit https://slysolutions.nl.
