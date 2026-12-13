#!/usr/bin/env python3
"""Sly Weather icon: writes icon-touch.png (180x180, full square) and icon-tab.png (64x64, rounded, transparent corners)
next to this script. build.py inlines both in the page as data URLs, so the browser tab and a shortcut on a phone
show the icon without an extra request, and the icon travels along when the page is saved and opened locally.

Sly Weather is also an installable app, and a manifest can only point to files. So the same drawing is written to
../site/weather/ as well: icon-192.png and icon-512.png (rounded tile), icon-maskable-512.png (full square, the drawing
inside the safe zone that Android may cut a circle from) and apple-touch-icon.png (kept in the service worker's list).

The drawing: a light cloud with orange rain, and an amber sun with short rays behind it. Rain for your own spot,
with the sun never far away."""
import math, os
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__))
BG, INK, ORANGE, AMBER = '#14171B', '#E7E9EC', '#F68712', '#FFB066'
S = 8                                    # supersample for smooth edges

def stroke(d, a, b, w, fill):
    """A straight line from a to b with round ends."""
    d.line([a, b], fill=fill, width=round(w))
    for x, y in (a, b):
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=fill)

def cloud(d, P, u, fill, grow=0.0):
    """Three circles on a flat base. grow makes the cloud a little larger: drawn in the background colour first,
    it cuts a dark edge out of the sun behind it."""
    for cx, cy, r in ((.31, .50, .15), (.53, .40, .215), (.73, .52, .13)):
        x, y = P(cx, cy); r = (r + grow) * u
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
    d.rectangle([*P(.31, .47 - grow), *P(.73, .65 + grow)], fill=fill)

def weather(d, n, ox, oy, k):
    """The drawing in a box of k * n pixels at offset (ox, oy), both as fractions of the icon size n."""
    P = lambda x, y: ((ox + x * k) * n, (oy + y * k) * n)
    u = k * n
    sx, sy = .70, .31                    # the sun, top right behind the cloud
    for i in range(8):                   # eight short rays; the cloud hides the ones behind it
        a = math.radians(i * 45 + 22.5)
        stroke(d, P(sx + .20 * math.cos(a), sy - .20 * math.sin(a)), P(sx + .275 * math.cos(a), sy - .275 * math.sin(a)), .075 * u, AMBER)
    x, y = P(sx, sy); r = .135 * u
    d.ellipse([x - r, y - r, x + r, y + r], fill=AMBER)
    cloud(d, P, u, BG, grow=.035)
    cloud(d, P, u, INK)
    for x in (.36, .55, .74):            # three slanting streaks of rain
        stroke(d, P(x, .76), P(x - .07, .93), .085 * u, ORANGE)

def draw(size, rounded, k):
    """One icon of size x size pixels, the drawing in a box of k times the size. rounded: dark tile with round corners
    on a transparent ground; otherwise a full dark square (phones cut their own shape out of it, so the drawing stays
    further from the edge)."""
    n = size * S
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0) if rounded else BG)
    d = ImageDraw.Draw(im)
    if rounded:
        d.rounded_rectangle([0, 0, n - 1, n - 1], radius=n * 0.22, fill=BG)
    o = (1 - k) / 2
    weather(d, n, o - 0.03 * k, o - 0.01 * k, k)
    return im.resize((size, size), Image.LANCZOS)

SITE = os.path.join(H, '..', 'site', 'weather')
ICONS = (                                # file, pixels, rounded tile, share of the icon the drawing takes
    (os.path.join(H, 'icon-touch.png'), 180, False, 0.66),
    (os.path.join(H, 'icon-tab.png'), 64, True, 0.88),
    (os.path.join(SITE, 'icon-192.png'), 192, True, 0.80),
    (os.path.join(SITE, 'icon-512.png'), 512, True, 0.80),
    (os.path.join(SITE, 'icon-maskable-512.png'), 512, False, 0.62),
    (os.path.join(SITE, 'apple-touch-icon.png'), 180, False, 0.66),
)
for out, size, rounded, k in ICONS:
    im = draw(size, rounded, k)
    # Few colours are enough for a flat drawing: a palette keeps the icons small, also inside the one HTML file
    im = im.quantize(64, method=Image.Quantize.FASTOCTREE) if rounded else im.convert('RGB').quantize(64, method=Image.Quantize.MEDIANCUT)
    im.save(out, optimize=True)
    print('written', os.path.relpath(out, os.path.join(H, '..')), os.path.getsize(out), 'bytes')
