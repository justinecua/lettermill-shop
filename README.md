# Lettermill

A shop for 100 original display fonts for branding, posters and packaging. Every letter is drawn by code from one shared set of skeletons, so no outline is copied or traced from an existing typeface. Fonts are sold one at a time, or all together as a bundle, through [Polar](https://polar.sh).

- **The shop** (`/`): browse by category, search and preview every font. Previews are pre-rendered SVG outlines, so visitors never download the real font files.
- **The owner dashboard** (`/dashboard`): test each font with your own text and size, download its OTF, TTF, WOFF2 and buyer zip, and set its price and checkout link.
- **The font lab** (`fontlab/`): builds every font, preview and proof sheet with one command.

## Stack

| Folder | What it is |
|---|---|
| `fontlab/` | Python, [fontTools](https://github.com/fonttools/fonttools) and [skia-pathops](https://github.com/fonttools/skia-pathops). Draws and builds the fonts. |
| `backend/` | Django 5.2, Django REST Framework and PostgreSQL with raw SQL. Handles owner login, prices and checkout links, and the private font files. See [`backend/README.md`](backend/README.md). |
| `frontend/` | React 19 (JavaScript), Vite 8 and Tailwind CSS 4. The shop and the owner dashboard, in light and dark mode. |

There is no public sign-up. Owner accounts are created from the command line, and the app never handles card or bank details: Polar runs the checkout.

## The fonts

The shop groups the fonts into eight categories: sans, rounded, serif, hand-drawn, outline, retro, textured and tech.

Every font has A–Z, Ñ, 0–9, common punctuation, ★ and ❄. Lowercase letters show the capitals. All 100 fonts share one set of letter skeletons (`fontlab/constants/glyphs.py`) and draw them in different ways (`fontlab/styles/`).

<details>
<summary>All 100 fonts</summary>

| Font | Style |
|---|---|
| Peppermint | Heavy rounded capitals with candy-cane stripes cut inside every stroke. |
| Starcut | Faceted capitals cut like a parol star, with a groove down every stroke. |
| Twinkle | Capitals strung from light bulbs on a thin wire. |
| Daydream | Light capitals drawn with a slanted pen: hairline crossbars and thick stems. |
| Clarity | A clean geometric sans with even strokes and flat ends. |
| Bubblegum | Fat, bubbly letters with a thin inline cut running through every stroke. |
| Arcade | Pixel capitals snapped to a square grid. |
| Shadowline | Rounded capitals with a solid drop shadow set just apart from each letter. |
| Cutout | A bold stencil: strokes stop short of each other and round letters keep their bridges. |
| Pillar | A retro slab serif with flat slabs on straight ends and balls on curved ones. |
| Meltdown | Soft, rounded letters that drip below the baseline. |
| Lumen | A hairline geometric sans. |
| Monolith | A black geometric sans with heavy, even strokes. |
| Tower | A tall, bold condensed sans. |
| Horizon | A wide, light extended sans. |
| Pebble | A rounded sans with soft ends and corners. |
| Velocity | A bold italic sans that leans forward. |
| Contour | An outline sans with crisp hollow letters. |
| Signet | A high-contrast pen display with sharp hairlines. |
| Vector | A chamfered tech sans with cut corners. |
| Ledger | A light slab serif. |
| Pinstripe | A bold geometric sans with a fine line down every stroke. |
| Cloud | A thin rounded sans. |
| Chunk | A heavy rounded black. |
| Spire | A light, tall condensed sans. |
| Titan | A wide black extended sans. |
| Breeze | A light italic sans. |
| Dispatch | A slanted slab serif. |
| Blueprint | A light stencil sans. |
| Chisel | Capitals drawn with a broad chisel marker. |
| Dotline | Capitals traced in round dots. |
| Flare | Hand-lettered capitals whose strokes flare at the ends. |
| Brushpen | Brush-pen capitals that taper at each end. |
| Engrave | Outlined capitals filled with diagonal hatching. |
| Doodle | Hand-drawn capitals with a gentle wobble. |
| Triline | A rounded outline with a line down the middle. |
| Neon | A thin rounded tube outline. |
| Keystroke | A light slab monospace. |
| Terminal | A bold slab monospace. |
| Retrograde | A bold sans that leans backward. |
| Prism | A light chamfered sans. |
| Couture | A high-contrast fashion serif with ball terminals. |
| Allure | The fashion serif in italic. |
| Speedline | Bold capitals sliced into horizontal stripes. |
| Halftone | Bold capitals filled with a print dot screen. |
| Glitch | Bold capitals sliced and shifted like a broken screen. |
| Sketch | Pencil-sketch capitals traced twice. |
| Popout | Outlined capitals on a solid 3D shadow. |
| Column | An ultra-condensed black sans. |
| Capsule | A rounded stencil. |
| Stamp | Rounded capitals with a worn rubber-stamp texture. |
| Atelier | A bold high-contrast serif. |
| Gala | A delicate light high-contrast serif. |
| Muse | A condensed high-contrast serif. |
| Regal | A wide high-contrast serif. |
| Dash | Striped capitals in italic. |
| Pulse | A light glitch sans. |
| Newsprint | Capitals in a fine newspaper dot screen. |
| Graphite | Pencil capitals sketched three times. |
| Marquee | Outlined capitals on a deep 3D shadow. |
| Slim | A light ultra-condensed sans. |
| Kiln | Medium rounded capitals with a worn texture. |
| Ration | A bold condensed rounded stencil. |
| Fresco | Bold brush-pen capitals. |
| Quill | Fine brush-pen capitals. |
| Bloom | Light flared hand-lettering. |
| Rocket | A wide heavy italic sans. |
| Lantern | A bold rounded tube outline. |
| Orbit | A wide light rounded sans. |
| Gumdrop | A wide extra-heavy rounded black. |
| Etch | Light outlined capitals with fine hatching. |
| Banner | A condensed triline. |
| Radar | Capitals of large round dots. |
| Morse | Capitals of small, tight dots. |
| Facet | Chamfered capitals with a fine groove. |
| Matrix | Square LED-pixel capitals. |
| Bitmap | Heavy pixel capitals. |
| Torch | Heavy capitals with a deep detached shadow. |
| Rally | A bold italic stencil. |
| Drift | Hand-drawn italic capitals. |
| Syrup | Slim capitals with long drips. |
| Varsity | An italic inline sans. |
| Hollow | A light outline sans. |
| Frame | A wide outline sans. |
| Glow | An italic rounded tube outline. |
| Atlas | A medium extended sans. |
| Summit | A heavy condensed sans. |
| Harbor | A medium slab serif. |
| Anchor | A bold condensed slab serif. |
| Gazette | A light italic slab serif. |
| Ticker | A medium slab monospace. |
| Sundae | Lighter bubble capitals with an inline cut. |
| Fizz | Italic bubble capitals. |
| Comet | Italic capitals with a detached shadow. |
| Bulb | Small-bulb marquee capitals. |
| Swirl | Rounded capitals with fine candy stripes. |
| Gem | Heavy chamfered capitals with a deep groove. |
| Sterling | Italic engraved capitals. |
| Shutter | A condensed striped sans. |
| Signal | A bold italic glitch sans. |

</details>

## Setup

You need Python 3, Node 20 or newer, and Docker.

```sh
cd fontlab
python3 -m venv env && env/bin/pip install -r requirements.txt
env/bin/python build_fonts.py

cd ../backend
cp .env.example .env            # then fill in SECRET_KEY and DB_PASSWORD
docker compose up -d
cd kislapProj
python3 -m venv env && env/bin/pip install -r requirements.txt
env/bin/python manage.py migrate
env/bin/python manage.py import_fonts
env/bin/python manage.py create_owner <username> <email>
env/bin/python manage.py runserver 8010

cd ../../frontend
cp .env.example .env
npm install
npm run dev
```

Open http://localhost:5180 for the shop and http://localhost:5180/dashboard for the dashboard, and log in with the owner account.

## How the files flow

`fontlab/build_fonts.py` writes:

- `backend/private/fonts/<slug>/`: the OTF, TTF and WOFF2 files and `<Family>.zip` (all three plus the licence), with `manifest.json` beside the folders. Only signed-in owners can get them, through the API. The zip is the file buyers get.
- `backend/private/bundle/Lettermill-Font-Bundle.zip`: every font in one zip (a folder per font with its OTF, TTF and WOFF2, plus one `README.txt` and one `LICENSE.txt` for the whole bundle). `build_fonts.py` rewrites it on every build. This is the file to attach to the $20 bundle product in Polar.
- `frontend/public/previews/<slug>.json`: SVG outlines of a few sample words. The shop draws these, so the real font files are never public.
- `fontlab/proofs/<slug>.svg`: a test sheet of every character.

`manage.py import_fonts` loads `manifest.json` into the database and removes fonts that are no longer in it. Run it again after rebuilding the fonts.

## Selling a font

1. In Polar, create a one-time product for the font and add its zip (download it from the font's ZIP button on the dashboard) as a file download benefit.
2. Copy the product's checkout link into that font's **Sales settings** on the dashboard, and set the price shown in the shop. The shop shows **Coming soon** for a font until its link is saved.

## Checks

- `env/bin/python manage.py test account catalog --noinput` in `backend/kislapProj/` (with the database running)
- `npm run build` in `frontend/`

## Hosting

The site must be at the root of its domain, and the host must serve `index.html` for `/dashboard`. Don't serve `backend/private/` as static files: the API reads it directly.

## Licence

The font licence that buyers receive is in `fontlab/constants/samples.py` and on the shop's licence page. The built font files (`backend/private/`) are not in this repository.
