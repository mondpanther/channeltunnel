# The trains that never came

A systematic list of every publicly announced new rail service through the Channel
Tunnel between the UK and the European continent, from the Channel Tunnel Act
onwards — with, in each case, the launch year that was promised at the time.

45 announcements, 1989–2026. 29 never produced a train.

## Publishing to GitHub Pages

This is a plain Jekyll site using GitHub Pages' built-in support — no gems to install,
no build step.

1. Create the repo on GitHub and push:

   ```bash
   git init -b main
   git add -A
   git commit -m "Channel Tunnel promises: systematic list 1989-2026"
   git remote add origin git@github.com:<you>/channeltunnel.git
   git push -u origin main
   ```

2. On GitHub: **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
   branch `main`, folder `/ (root)`. The site appears at
   `https://<you>.github.io/channeltunnel/` within a minute or two.

3. Set `github_username` in `_config.yml` so the footer link resolves.

To preview locally (optional): `gem install bundler jekyll && jekyll serve`.

## Layout

| Path | What it is |
|---|---|
| `index.md` | The publication itself — commentary plus the full list |
| `data/announcements.csv` | The list as structured data, one row per announcement |
| `assets/timeline.svg` | The announced-to-promised chart, generated from the CSV |
| `scripts/make_chart.py` | Regenerates the chart: `python3 scripts/make_chart.py` |
| `_layouts/default.html` | Self-contained page layout and CSS (light and dark) |

## Editing

`data/announcements.csv` is the source of truth for the chart; `index.md` carries the
prose and the linked tables. If you add a row, add it to both and re-run the chart
script.

Columns in the CSV:

- `announced` — date of the announcement (`YYYY-MM` or `YYYY-MM-DD`)
- `announced_year` — decimal year, for plotting
- `actor` — who announced it
- `promise` — what was announced
- `promised_label` — the launch date as stated at the time, verbatim where possible
- `promised_year` — decimal year, for plotting; a nominal value where no year was given
- `outcome` — `never` | `delivered` | `pending`
- `outcome_note` — what actually happened
- `source` — a contemporaneous or authoritative source

## Sourcing rules

- An entry qualifies if someone with a plausible claim to deliver it publicly announced
  a new or restored through-tunnel rail service. Vague expressions of interest are out.
- The promised year is the one stated **at the time of that announcement**, never a later
  revision. Re-announcements with new dates get their own row — the re-announcement is
  the phenomenon being documented.
- Freight, sleeper and beyond-London schemes are in scope alongside London–Paris.

Claims that could not be verified are excluded and flagged at the foot of `index.md`
(a 2009 Deutsche Bahn announcement; Virgin cross-Channel interest in 2019/2021; a 2021
Trenitalia London bid; a Eurostar London–Milan route).
