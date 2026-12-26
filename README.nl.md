# Sly Weather

Weer en buien voor één of meer zelfgekozen plekken in Nederland, in één HTML-bestand (`sly-weather.html`, net onder 1 MB), in het Nederlands en Engels, zonder je locatie te delen.

## Gebruik

Open `sly-weather.html` in een browser (ook rechtstreeks vanaf schijf, of via een simpele webserver). Eerste keer: zoom in op de ingebouwde kaart, tik je plek aan, of zoek op plaatsnaam, wijk of 4-cijferige postcode (die lijsten zitten in het bestand; bij een postcode zie je plaats en wijk); geef de plek een naam, bewaren. De knop "Details" op de kaart zet wijk- en buurtnamen, autowegen, hoofdwegen (vanaf zoom 10,5) en gemeentenamen aan of uit. De kaart zoomt tot niveau 13 (±1 px = 12 m); verder heeft met een afronding op ±1 km geen zin en wordt de vereenvoudigde lijndata zichtbaar. Plaatsen staan donker, wijken en buurten (namen die niet in de officiële woonplaatsenlijst staan) licht en cursief. Daarna haalt de app de verwachting op.

Bovenaan staat één rij: de plekkiezer, ✕ om de gekozen plek te verwijderen, + voor een nieuwe plek en ⌖ voor "Mijn locatie" (alleen via https, zodra er een plek is bewaard). Mijn locatie toont het weer voor waar je nu bent, afgerond zoals een tik op de kaart, en vraagt de positie bij elke verversing opnieuw, zodat het weer met je meegaat. De app onthoudt alleen dát Mijn locatie aan staat, niet waar je bent; de plek zelf wordt pas opgeslagen als je op "Bewaar" tikt. Onder ≡ staan ook de knoppen "Uitleg" (korte handleiding, ook op het eerste scherm) en "Privacy" (klapt de privacytekst onderaan open). Rechtsonder verschijnt na scrollen een oranje knop "Naar boven", en dezelfde pijl staat dan ook in de bovenbalk.

Tegel Tijdlijn: uren en week in één (3 u tot 7 d) met neerslagstaven, temperatuur (hoogste van de dag in rood, laagste van de nacht in blauw), wind en bewolking; sleep erover en een kaartje direct eronder (pinch of muiswiel om te zoomen, slepen, in te klappen) plus een uitgeschreven verwachting volgen dat moment (de grote kaart volgt ook). Staat de cursor op nu, dan staan ook de buienregel en de kerngetallen van de tegel Nu erbij. Binnen de radaruren toont de kaart het radarbeeld, daarna een grof modelraster over Nederland (±40 km). Menu Delen (≡): tik om een deel aan of uit te zetten (bewaard), lang indrukken om even alleen dat deel te zien.

Wind: windkracht van Beaufort voorop (Bft, 0 windstil tot 12 orkaan, met de naam zoals "matig") en km/u erbij. De tijdlijn heeft rechts een smalle Bft-as over de hele hoogte.

Verhaal: onder het kaartje één doorlopende tekst over vandaag uit alle opgehaalde gegevens voor jouw plek, los van de cursor: eerst het komende uur (radar, temperatuur, wind, of het buiten nog nat is van eerdere regen, gladheid rond het vriespunt, mist), dan de rest van de dag, de nacht en 's avonds ook morgen. Het verhaal noemt geen bronnen maar zegt in woorden hoe zeker iets is: zonder voorbehoud als er een meting is of radar en model het eens zijn, "waarschijnlijk" of "mogelijk" als alleen het model het zegt (bij regen naar de kans: 80% of meer zonder voorbehoud, 50 tot 80% waarschijnlijk, minder mogelijk). Ziet alleen de radar een lichte bui en het model niets, dan staat er dat er wat lichte regen of motregen kan vallen. In nerd mode staat per onderwerp waar het op steunt ("verhaal · regen komend uur" en zo verder).

Zicht en mist: meet een weerstation binnen 15 km minder dan 2 km zicht, dan staat dat in de tegel Nu met station, afstand en tijd ("Zicht: 160 m, dichte mist · gemeten in Eindhoven (6 km, 17:10)"). Is er geen zichtmeter binnen 15 km, maar meten de twee dichtstbijzijnde (tot 50 km) allebei mist, dan staat er "Mist in de omgeving: 170 m in Volkel (28 km), 208 m in Eindhoven (29 km)". Anders vult het model in: "Zicht: mist · modelschatting". Het model zegt alleen mist of geen mist; "dichte mist" komt alleen uit een meting. Het grote weerwoord volgt het zicht: gemeten mist heet Mist, ook als het model bewolkt zegt, en geen mist gemeten bij modelmist heet bewolkt. Het verhaal zegt "mistig (zicht 200 m)" bij een meting en anders "waarschijnlijk" of "mogelijk mistig", en tot ongeveer hoe laat de mist blijft; dat eindigt op hetzelfde moment als het woord mist in de tijdlijn. Bij mist en vorst verschijnt één rustige regel: "Let op: aanvriezende mist. Wegen en fietspaden kunnen plaatselijk glad zijn." Die regel is op je toestel berekend uit meting en model en is geen officiële waarschuwing. De grote temperatuur blijft van het model; wijkt het station een graad of meer af, dan staat de gemeten temperatuur eronder. Komen licht, zicht en temperatuur van hetzelfde station, dan staat de bron alleen op de laatste regel.

Tegelmodus: zet `?tile=strip` achter het adres (of `?tile=now,strip`; ook `map`, `chart`, `days`) en je ziet alleen die tegel(s) met de plaatsnaam erbij, als link naar de hele app. Handig als snelkoppeling op het beginscherm: open die URL in de browser en kies "Toevoegen aan startscherm"; is de app geïnstalleerd, dan opent hij daarin. Lang indrukken van het app-icoon geeft kant-en-klare snelkoppelingen (Buien, Nu, Tijdlijn, Radar). Een echte Android-widget is vanuit een webapp niet mogelijk; dat zou een app-schil vragen.

Taal: NL/EN-knop rechtsboven (standaard volgt de browsertaal). Tegels: de tijdlijn staat standaard bovenaan; met ▲▼ verplaats je ze, met de pijl (of een tik op de titel) klap je ze in; volgorde en inklapstand worden onthouden. In nerd mode kun je de volgorde herstellen.

Thema's: Auto, Licht, Donker en Nerd (knoppen rechtsboven). Nerd mode toont onderaan het verzoeklog: precies wat je toestel heeft verstuurd, plus ruwe waarden. Instellingen (afronding, model, radar aan/uit, handmatige coördinaten, tegelvolgorde herstellen, alles wissen) staan in een eigen blok: in nerd mode altijd zichtbaar, in de andere thema's via Menu → Instellingen. Afronding: zo grof wordt je plek afgerond voordat hij naar Open-Meteo gaat. Model: standaard het KNMI-model; bij "best match" kiest Open-Meteo zelf. In en rond Nederland is dat doorgaans hetzelfde KNMI-model, pas ver over de grens verschilt het. Voor de privacy maakt de keuze niets uit: beide verzoeken gaan naar Open-Meteo, het KNMI krijgt niets.

## Wat verlaat je toestel

Per verversing precies vier verzoeken:

1. `api.open-meteo.com`: een op 0,01° (≈1 km) afgerond coördinaat, model `knmi_seamless` (KNMI HARMONIE via Open-Meteo). Levert actueel weer, kwartierneerslag 24 u, uurwaarden 7 dagen (ook het zicht), dagwaarden.
2. `api.open-meteo.com`: een vast raster van 10 x 10 modelpunten over heel Nederland (uurneerslag, 7 dagen) voor het kaartje na de radaruren. Voor iedereen identiek, zegt niets over jou.
3. `image.buienradar.nl`: het landelijke radarbeeld (24 beelden van 5 minuten: afgelopen uur en komend uur) als één sprite. Dit verzoek is voor iedereen identiek. De buienverwachting voor jouw plek wordt uit de pixels op je eigen toestel afgelezen.
4. `data.buienradar.nl`: de landelijke metingen van de KNMI-weerstations (temperatuur, wind, zonkracht, regen, zicht, luchtvochtigheid, grondtemperatuur), ook voor iedereen identiek. Je toestel kiest zelf het dichtstbijzijnde station; dat geeft het gemeten "nu", hoe licht of grauw het buiten is en of er mist is.

De GPS-knop (in de kiesmodus) en de knop "Mijn locatie" vragen de positie aan het toestel en ronden die meteen af; de ruwe positie wordt niet bewaard en verlaat het toestel niet. Een Content-Security-Policy in de pagina dwingt dit af: de browser staat alleen `api.open-meteo.com`, het radarbeeld van Buienradar (`image.buienradar.nl`, dat doorverwijst naar `image-cdn.buienradar.nl`) en de stationsmetingen (`data.buienradar.nl`) toe, en alleen de ingebakken scripts mogen draaien. Browsers staan locatie alleen toe via https of een app-schil; bij een lokaal geopend bestand legt de app uit waarom het niet werkt. De knop "Mijn plek" zoomt naar je opgeslagen plek.

## Bronnen

- Open-Meteo (CC BY 4.0), KNMI-model
- Buienradar, landelijk radarbeeld `RadarMapRainNL` 550×512; hoekpunten N 54,75 / Z 49,41 / W 0 / O 10 (Mercator), geijkt met `src/radar_ijking.py`
- Kaart: CBS/Kadaster gemeente- en provinciegrenzen 2025 via cartomap.github.io (vereenvoudigd, 3 decimalen); 7484 namen: plaatsen uit GeoNames (CC BY 4.0) en de 4pp-woonplaatsenlijst, plus 3909 wijken en buurten (OSM place=suburb/quarter/neighbourhood); een naam geldt als plaats als hij in de officiële woonplaatsenlijst staat, anders als wijk; 4077 PC4-postcodecentroïden uit 4pp (github.com/bobdenotter/4pp, afgeleid van CBS); snelwegen (met A-nummer), autowegen (N), hoofdwegen (primary, vanaf zoom 10,5) en drukke binnenwegen (secondary, vanaf zoom 11,5), grote rivieren en kanalen uit OpenStreetMap via Overpass (© OpenStreetMap-bijdragers, ODbL; ontdubbeld op één rijbaan, vereenvoudigd tot ±60 m en opgeslagen als polyline-tekst). Kaartdata samen ±520 KB; bouwscripts staan in `src/` niet, de ruwe downloads (±150 MB) zijn weggegooid.
- Leaflet 1.9.4 (ingebakken), lettertypen Manrope en Space Mono (ingebakken)

## Opnieuw bouwen

```
python3 src/build.py
```

Bewerk `src/app_template.html` (alle code en stijl staan daar), bouw opnieuw, klaar. `build.py` berekent ook de sha256-hashes voor de Content-Security-Policy en schrijft twee bestanden: `site/weather/index.html` (met manifest, service worker en deelvoorbeeld) en `sly-weather.html` (los bestand voor vanaf schijf, zonder die regels). Het script drukt de grootte van de gehoste pagina in bytes af en de ruimte die over is, en stopt zonder te schrijven boven 1.048.576 bytes. Voeg je een nieuwe databron toe, zet de host dan ook in de CSP in `build.py`. `python3 src/make_icon.py` (heeft Pillow nodig) schrijft het pictogram: `src/icon-tab.png` voor het tabblad en `src/icon-touch.png` voor een snelkoppeling op een telefoon, een wolk met regen en een zon erachter. De build zet beide als data-URL in de pagina: geen verzoek, geen extra bestand, en ook het losse bestand heeft het pictogram. Een manifest kan alleen naar bestanden verwijzen; daarom schrijft het script dezelfde tekening ook naar `site/weather/`: `icon-192.png`, `icon-512.png` en `icon-maskable-512.png` voor de geïnstalleerde app, en `apple-touch-icon.png`.

## Live op slysolutions.nl/weather

Sinds 15 november 2026 draait de app op <https://slysolutions.nl/weather/> (map `public_html/weather` op de cPanel-hosting, los van de rest van de site). <https://slysolutions.nl/slyweather/> verwijst daarnaar door: een map met alleen een `.htaccess` (301), bewaard in `Apps/sly-lab/redirects/slyweather/`. De uploadmap staat in `site/weather/`: `index.html` (de gebouwde app, `build.py` schrijft hem daar ook heen), `manifest.webmanifest`, `sw.js` (service worker: pagina netwerk-eerst, offline uit cache; weerdata wordt nooit gecachet), vier iconen, `og-image.png` (deelvoorbeeld voor WhatsApp en dergelijke, 1200×630), `.htaccess` (MIME-types, gzip via mod_deflate, cache-tijden, en een Permissions-Policy-kop: locatie alleen voor de eigen pagina vanwege de knop "Mijn locatie", en camera, microfoon en de rest van de apparaattoegang uit). Nieuwe versie uitrollen: `python3 src/build.py`, daarna `index.html` opnieuw uploaden (de service worker haalt hem bij het volgende bezoek op), plus `.htaccess` of `og-image.png` als die veranderd zijn (`.htaccess` eerst als er koppen veranderen). Bij wijzigingen aan sw.js zelf de cachenaam `sly-weather-v1` ophogen.

Bezoek tellen zonder tracking: in cPanel onder Metrics → *Visitors* (laatste hits, filter op `/weather/`) en *Awstats* (dagelijks bijgewerkt, pagina's per dag/maand). Dat zijn serverlogs, geen scripts of cookies in de app.

## Naar Android

Het bestand is bedoeld om later in een WebView-schil te zetten, bijvoorbeeld met Capacitor:

```
npm init @capacitor/app   # kies een naam, zet sly-weather.html als index.html in de www-map
npx cap add android
npx cap open android      # bouw de APK in Android Studio
```

Permissies: `INTERNET`, en `ACCESS_FINE_LOCATION` alleen als je de GPS-knop wilt laten werken. Geen Google-diensten. Op een eigen https-domein is het bestand meteen als PWA op het beginscherm te zetten.

## Bekende beperkingen

- De intensiteit uit de radarpixels is een schatting op kleur (licht/matig/zwaar); de millimeters komen van Open-Meteo.
- Het "nu"-beeld in de radarsprite is aangenomen als beeld 13 van 24 (12 terug, 12 vooruit). Controleer dit bij echte regen in nerd mode; afwijking is hooguit 5 minuten.
- De ingebouwde kaart dekt alleen Nederland. Daarbuiten: coördinaten handmatig invullen onder Menu → Instellingen.
- Wegen en rivieren zijn vereenvoudigd tot ±60 m en tonen één rijbaan; de A10-ring en knooppunten zijn daardoor schematisch. Plaatsnamen en postcodecentroïden zijn nauwkeurig genoeg voor de afronding van ±1 km.
- Mist komt in banken: het station kan mist meten terwijl jouw straat helder is, en andersom. Voor veel plekken staat er geen station met een zichtmeter binnen 15 km; dan komt het zicht uit het model, en dat kan uren te vroeg of te laat zijn. De regel over aanvriezende mist is geen waarschuwing van het KNMI en kan vals alarm geven of iets missen.
- Officiële KNMI-waarschuwingen zijn vanuit een los HTML-bestand niet op te halen (KNMI vraagt een API-sleutel, MeteoAlarm staat geen browserverzoeken toe); in een app-schil of via een eigen domein kan dat wel.
- Postcodes zijn op 4 cijfers (PC4-centroïde, ±1 km). De volledige PC6-tabel (±460.000 regels) zou het bestand meerdere MB groter maken en voegt met de afronding op ±1 km niets toe; tik na het zoeken desnoods de stip nog even goed.

## Achtergrond

- [docs/BESLISSINGEN.md](docs/BESLISSINGEN.md): alle ontwerpkeuzes met reden en afgewezen alternatief.
- [docs/GEDACHTEGANG.md](docs/GEDACHTEGANG.md): hoe het project is bedacht en gegroeid, wat misging, hoe je verder bouwt.
