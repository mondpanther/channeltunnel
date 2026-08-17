#!/usr/bin/env python3
"""Generate assets/timeline.svg from data/announcements.csv.

One row per announcement. A line runs from the year it was announced to the year
service was promised for. Colour carries outcome; the outcome is also written in
the table on the page, so colour is never the only channel.
"""
import csv, os, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "data", "announcements.csv")
OUT = os.path.join(BASE, "assets", "timeline.svg")

X0, X1 = 1988, 2036          # year axis domain
LEFT, RIGHT = 232, 28        # margins
TOP, BOTTOM = 68, 54
ROW = 17.5
TODAY = 2026.62              # 17 August 2026

INK = "#0b0b0b"
INK2 = "#52514e"
MUTED = "#898781"
GRID = "#e1e0d9"
AXIS = "#c3c2b7"
SURFACE = "#fcfcfb"

COLOUR = {
    "never":     "#d03b3b",   # announced, never ran
    "delivered": "#0ca30c",   # eventually ran
    "pending":   "#52514e",   # still in the future
}
LABEL = {
    "never":     "Never ran (or abandoned)",
    "delivered": "Eventually ran, late",
    "pending":   "Still in the future",
}

rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
rows.sort(key=lambda r: float(r["announced_year"]))

W = 940
H = TOP + len(rows) * ROW + BOTTOM
PW = W - LEFT - RIGHT


def x(year):
    return LEFT + (float(year) - X0) / (X1 - X0) * PW


def esc(s):
    return html.escape(s, quote=True)


def short(actor):
    a = actor.split(" (")[0].split(" / ")[0].split(", with ")[0]
    return a if len(a) <= 30 else a[:29] + "…"


p = []
p.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
    f'height="{H}" font-family="system-ui, -apple-system, Segoe UI, sans-serif" '
    f'role="img" aria-label="Every announced new Channel Tunnel rail service, '
    f'1989 to 2026, plotted from the year it was announced to the year it was promised for.">'
)
p.append(f'<rect width="{W}" height="{H}" fill="{SURFACE}"/>')

# ---- title -----------------------------------------------------------------
p.append(
    f'<text x="{LEFT}" y="24" font-size="14" font-weight="600" fill="{INK}">'
    f'Announced &#8594; promised: 45 cross-Channel rail promises, 1989&#8211;2026</text>'
)

# ---- legend ----------------------------------------------------------------
lx = LEFT
for key in ("never", "delivered", "pending"):
    p.append(f'<line x1="{lx}" y1="41" x2="{lx+20}" y2="41" stroke="{COLOUR[key]}" stroke-width="2.5"/>')
    p.append(f'<circle cx="{lx}" cy="41" r="3" fill="{COLOUR[key]}"/>')
    p.append(f'<text x="{lx+27}" y="45" font-size="11" fill="{INK2}">{LABEL[key]}</text>')
    lx += 34 + len(LABEL[key]) * 6.1

# ---- year gridlines --------------------------------------------------------
plot_bottom = TOP + len(rows) * ROW
for yr in range(1990, X1 + 1, 5):
    gx = round(x(yr), 1)
    p.append(f'<line x1="{gx}" y1="{TOP-8}" x2="{gx}" y2="{plot_bottom+6}" stroke="{GRID}" stroke-width="1"/>')
    p.append(f'<text x="{gx}" y="{plot_bottom+22}" font-size="10.5" fill="{MUTED}" text-anchor="middle">{yr}</text>')

p.append(f'<line x1="{LEFT}" y1="{plot_bottom+6}" x2="{W-RIGHT}" y2="{plot_bottom+6}" stroke="{AXIS}" stroke-width="1"/>')

# ---- today marker ----------------------------------------------------------
tx = round(x(TODAY), 1)
p.append(f'<line x1="{tx}" y1="{TOP-14}" x2="{tx}" y2="{plot_bottom+6}" stroke="{INK}" stroke-width="1" stroke-dasharray="3 3" opacity="0.55"/>')
p.append(f'<text x="{tx-4}" y="{TOP-18}" font-size="10.5" fill="{INK2}" text-anchor="end">today</text>')

# ---- rows ------------------------------------------------------------------
for i, r in enumerate(rows):
    cy = TOP + i * ROW + ROW / 2
    a = float(r["announced_year"])
    b = float(r["promised_year"])
    c = COLOUR[r["outcome"]]
    xa, xb = round(x(a), 1), round(x(max(b, a + 0.25)), 1)

    p.append(f'<line x1="{LEFT}" y1="{round(cy,1)}" x2="{W-RIGHT}" y2="{round(cy,1)}" stroke="{GRID}" stroke-width="1" opacity="0.45"/>')

    tip = f'{r["announced"]} — {r["actor"]}: {r["promise"]} — promised {r["promised_label"]}'
    p.append(f'<g><title>{esc(tip)}</title>')
    p.append(f'<line x1="{xa}" y1="{round(cy,1)}" x2="{xb}" y2="{round(cy,1)}" stroke="{c}" stroke-width="2.5" stroke-linecap="round"/>')
    p.append(f'<circle cx="{xa}" cy="{round(cy,1)}" r="3.4" fill="{c}"/>')
    # open square = the promised date; filled = it was met
    if r["outcome"] == "delivered":
        p.append(f'<circle cx="{xb}" cy="{round(cy,1)}" r="3.4" fill="{c}"/>')
    else:
        p.append(f'<rect x="{xb-3.1}" y="{round(cy,1)-3.1}" width="6.2" height="6.2" fill="{SURFACE}" stroke="{c}" stroke-width="1.6"/>')
    p.append('</g>')

    yr_lab = r["announced"][:4]
    p.append(f'<text x="8" y="{round(cy+3.6,1)}" font-size="10.5" fill="{MUTED}">{yr_lab}</text>')
    p.append(f'<text x="44" y="{round(cy+3.6,1)}" font-size="10.5" fill="{INK2}">{esc(short(r["actor"]))}</text>')

p.append('</svg>')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(p))
print(f"wrote {OUT} ({len(rows)} rows, {W}x{H})")
