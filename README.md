# Sly Weather

**Weather and rain for your own spot in the Netherlands, without sharing your location.**
A single HTML file: no server, no account, no cookies, no analytics. Dutch and English.

Live: **https://slysolutions.nl/weather/** (open on your phone and choose *Add to home screen*). https://slysolutions.nl/slyweather/ redirects there.

*Nederlands: zie [README.nl.md](README.nl.md). Design decisions and background (Dutch): [docs/](docs/).*


## What it does

- Current temperature, feels-like, wind and humidity for one or more saved places.
- Shower timeline for the next two hours: when the current shower ends, when the next one starts, and a dry window.
- Precipitation in mm for the next hour and the next 12 hours.
- Hourly chart for 48 hours (temperature, precipitation, chance) and a 7-day forecast.
- Animated rain radar for the whole country, past hour and next hour.
- Built-in offline map of the Netherlands (municipalities, places, districts, motorways, rivers) to pick a spot by tapping, by place name or by four-digit postcode.
- Optional "My location" button (https only): shows the weather for where you are now, rounded on the device, and asks for the position again on every refresh so the weather follows you. The app remembers only that it is on, never where you are; the place is saved only if you choose to.
- One compact place row (selector, remove, new place, my location), a short "How it works" guide on the first screen and in the menu, and a privacy text that stays at the bottom, folded to its first sentence.
- Three themes in the Sly Solutions style (light, dark, nerd), reorderable and collapsible tiles (timeline first by default).
- Timeline tile: hours and week in one (3 h to 7 d) with rain bars, temperature (day high in red, night low in blue), wind and cloud cover; drag along it and a small map right under it (pinch or scroll to zoom, drag to pan, collapsible) plus a written forecast follow that moment (the big map follows too). With the cursor on now, the tile also shows the Now tile's shower line and key numbers. Within the radar hours the map shows the radar frame, beyond that a coarse model grid over the Netherlands (about 40 km).
- Timeline details (1.9): only the orange handle moves the time (the rest of the timeline scrolls the page), the Now button turns orange when you are away from now, the past is veiled, wind on a fixed scale over the full height with a narrow Bft axis (Beaufort 2, 4, 6, 8), and a dotted line for the chance of precipitation. The small map uses the same base as the big map (municipalities, rivers, roads and names by zoom, up to 16x) and shows the weather, temperature and wind at the chosen moment in its top-left corner. Both maps have a lock: locked means + and − only and the page scrolls over the map.
- Wind as Beaufort force first (Bft, with its name such as "moderate") and km/h alongside. The key numbers show the chance this hour, the peak in 12 hours and how long the dry window lasts.
- One flowing story for today under the small map, written from all data fetched for your place and independent of the cursor: first the next hour (radar, temperature, wind, whether it is still wet outside after earlier rain, slippery near freezing, fog), then the rest of the day, tonight and in the evening tomorrow. The story names no sources; it says in words how certain something is: plain when there is a reading or radar and model agree, "probably" or "possibly" when only the model says so (for rain by its chance: 80% or more plain, 50 to 80% probably, less possibly). When only the radar sees a light shower and the model nothing, it says some light rain or drizzle is possible. Nerd mode shows per topic what the story rests on ("story · rain next hour" and so on).
- Visibility and fog: when a weather station within 15 km measures less than 2 km visibility, the Now tile says so with station, distance and time ("Visibility: 160 m, dense fog · measured at Eindhoven (6 km, 17:10)"). Without a station within 15 km, but with fog at both nearest stations (up to 50 km), it says "Fog in the area: 170 m at Volkel (28 km), 208 m at Eindhoven (29 km)". Otherwise the model fills in, in words and marked as a model estimate. The model only says fog or no fog; "dense fog" comes from a reading only. The big weather word follows the visibility: measured fog is called Fog even when the model says cloudy. The story says "foggy (visibility 200 m)" with a reading and otherwise "probably" or "possibly foggy", and until about when; that end matches the timeline readout. When the station differs one degree or more from the model, its temperature is shown under the big number. Fog at or below freezing gives one calm line: "Heads up: freezing fog. Roads and cycle paths may be slippery in places." It is computed on the device from readings and the model and is not an official warning. Fog comes in banks, so the station can differ from your street.
- Fast start: the service worker shows the saved version at once and fetches a new one in the background (a button offers to load it); while the file is still coming in, a short loading screen in the Sly Solutions style is shown instead of a half-built page.
- Sections menu (≡): tap a section to switch it on or off (saved), press and hold to show only that one while the menu is open.
- Tile mode: add `?tile=strip` (or `?tile=now,strip`, `tl`, `map`, `chart`, `days`) to the URL to show only those tiles with the place name, handy as a home-screen shortcut. Long-press the installed app icon for ready-made shortcuts (Showers, Now, Radar, Timeline).

## Privacy by design

Exactly four requests leave your device per refresh:

1. One request to **Open-Meteo** (KNMI HARMONIE model) with your coordinate **rounded to about 1 km**.
2. One request to **Open-Meteo** for a **fixed grid of 10 x 10 model points over the whole Netherlands** (hourly precipitation, 7 days), used for the map beyond the radar hours. The grid is identical for everyone and says nothing about you.
3. One request for the **national Buienradar radar image**, which is identical for everyone. The local rain nowcast is read from that image on your device.
4. One request for the **national readings of the KNMI weather stations** via Buienradar (temperature, wind, sunshine power, rain, visibility, humidity, ground temperature), also identical for everyone. Your device picks the nearest station itself; it gives the measured "now", how light or dull it is outside and whether there is fog.

No geocoding, no map tiles, no third-party fonts or scripts: the map, fonts and Leaflet are embedded in the file. Saved places and settings live in your browser's local storage. "Nerd mode" shows a log of every outgoing request. Settings (rounding of your place, model, radar on or off, manual coordinates, wipe all local data) are in a block of their own: always visible in nerd mode, in the other themes through Menu → Settings. The model choice there (KNMI or Open-Meteo "best match") changes nothing for privacy: both requests go to Open-Meteo with the same rounded place, and in and around the Netherlands "best match" usually is the same KNMI model. Location is used only when you press a button: the raw position is rounded at once, never stored and never leaves the device. A Content-Security-Policy in the page makes the browser enforce all of this: only Open-Meteo and the two Buienradar hosts (radar image, station readings) are allowed, nothing else can load or run.

## Run it yourself

Download [`sly-weather.html`](sly-weather.html) from this repository (the download button on that page; it is always the newest version) and open it in a browser, or host the `site/weather/` folder on any https server (then it is installable as a PWA and works offline). The `.htaccess` in that folder (Apache) sets MIME types, compression, cache times and a Permissions-Policy header: location for the page itself, because of the "My location" button, and camera, microphone and every other device feature off.

## Build from source

```bash
python3 src/build.py
```

`src/app_template.html` holds the app (CSS, HTML, JavaScript). `build.py` inlines the fonts, Leaflet, the map data from `src/data/` and the icon, computes the Content-Security-Policy hashes for the inline scripts, and writes `site/weather/index.html` (hosted copy with manifest, service worker and share preview) and `sly-weather.html` (standalone copy for opening from disk). It prints the size of the hosted page in bytes and the room left, and stops without writing above 1,048,576 bytes. Map data was prepared from CBS/Kadaster, OpenStreetMap (Overpass), GeoNames and the 4pp postcode table; the preparation scripts are not needed to build. `python3 src/make_icon.py` (needs Pillow) writes the icon: `src/icon-tab.png` for the browser tab and `src/icon-touch.png` for a shortcut on a phone, a cloud with rain and a sun behind it. The build puts both in the page as data URLs, so the icon costs no request and is part of the standalone file too. A manifest can only point to files, so the script also writes the same drawing to `site/weather/`: `icon-192.png`, `icon-512.png` and `icon-maskable-512.png` for the installed app, and `apple-touch-icon.png`.

## Data and licenses

Weather: [Open-Meteo](https://open-meteo.com) (CC BY 4.0) · radar: [Buienradar](https://www.buienradar.nl) · map: CBS/Kadaster, © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors (ODbL), [GeoNames](https://www.geonames.org) (CC BY 4.0), [4pp](https://github.com/bobdenotter/4pp) · Leaflet (BSD-2) · Manrope and Space Mono (OFL).

App: CC BY-NC-SA 4.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE) (name and logo excluded). A [Sly Solutions](https://slysolutions.nl) project.

## Feedback welcome

This is a first release and real-world feedback is the fastest way to improve it.

- **Bug or something unclear?** Open an [issue](../../issues/new?template=bug.md). A screenshot helps a lot.
- **Idea?** Open an [idea](../../issues/new?template=idea.md), or comment on an existing one.
- **Like it?** A star helps others find it, and the live app at [slysolutions.nl/weather](https://slysolutions.nl/weather/) is free to share.

Ideas that keep the app as data-light as it is now are the easiest to adopt.
