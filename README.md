# Lettermill

A shop for 120 original fonts for branding, posters and packaging. Every letter is drawn by code from one shared set of skeletons, so no outline is copied or traced from an existing typeface. Fonts are sold one at a time, or all together as a bundle, through [Polar](https://polar.sh).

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

The shop groups the fonts into nine categories: sans, rounded, serif, hand-drawn, calligraphy, outline, retro, textured and tech.

Every font has A–Z and a–z, Ñ ñ, Á É Í Ó Ú Ä Ö Ü (and their lowercase), 0–9, every symbol on a US keyboard, € £ ° • … — × ¡ ¿, ★ and ❄: 125 glyphs in all. Lowercase letters have their own skeletons with a 520-unit x-height (capitals are 700), and accents on lowercase letters sit above the x-height (`lower` in a glyph). All 120 fonts share one set of letter skeletons (`fontlab/constants/glyphs.py`) and draw them in different ways (`fontlab/styles/`).

<details>
<summary>All 120 fonts</summary>

| Font | Style |
|---|---|
| Peppermint | Heavy rounded letters with candy-cane stripes cut inside every stroke. |
| Starcut | Faceted letters cut like a parol star, with a groove down every stroke. |
| Twinkle | Letters strung from light bulbs on a thin wire. |
| Daydream | Light letters drawn with a slanted pen: hairline crossbars and thick stems. |
| Clarity | A clean geometric sans with even strokes and flat ends. |
| Bubblegum | Fat, bubbly letters with a thin inline cut running through every stroke. |
| Arcade | Pixel letters snapped to a square grid. |
| Shadowline | Rounded letters with a solid drop shadow set just apart from each letter. |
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
| Chisel | Letters drawn with a broad chisel marker. |
| Dotline | Letters traced in round dots. |
| Flare | Hand-lettered letters whose strokes flare at the ends. |
| Brushpen | Brush-pen letters that taper at each end. |
| Engrave | Outlined letters filled with diagonal hatching. |
| Doodle | Hand-drawn letters with a gentle wobble. |
| Triline | A rounded outline with a line down the middle. |
| Neon | A thin rounded tube outline. |
| Keystroke | A light slab monospace. |
| Terminal | A bold slab monospace. |
| Retrograde | A bold sans that leans backward. |
| Prism | A light chamfered sans. |
| Couture | A high-contrast fashion serif with ball terminals. |
| Allure | The fashion serif in italic. |
| Speedline | Bold letters sliced into horizontal stripes. |
| Halftone | Bold letters filled with a print dot screen. |
| Glitch | Bold letters sliced and shifted like a broken screen. |
| Sketch | Pencil-sketch letters traced twice. |
| Popout | Outlined letters on a solid 3D shadow. |
| Column | An ultra-condensed black sans. |
| Capsule | A rounded stencil. |
| Stamp | Rounded letters with a worn rubber-stamp texture. |
| Atelier | A bold high-contrast serif. |
| Gala | A delicate light high-contrast serif. |
| Muse | A condensed high-contrast serif. |
| Regal | A wide high-contrast serif. |
| Dash | Striped letters in italic. |
| Pulse | A light glitch sans. |
| Newsprint | Letters in a fine newspaper dot screen. |
| Graphite | Pencil letters sketched three times. |
| Marquee | Outlined letters on a deep 3D shadow. |
| Slim | A light ultra-condensed sans. |
| Kiln | Medium rounded letters with a worn texture. |
| Ration | A bold condensed rounded stencil. |
| Fresco | Bold brush-pen letters. |
| Quill | Fine brush-pen letters. |
| Bloom | Light flared hand-lettering. |
| Rocket | A wide heavy italic sans. |
| Lantern | A bold rounded tube outline. |
| Orbit | A wide light rounded sans. |
| Gumdrop | A wide extra-heavy rounded black. |
| Etch | Light outlined letters with fine hatching. |
| Banner | A condensed triline. |
| Radar | Letters of large round dots. |
| Morse | Letters of small, tight dots. |
| Facet | Chamfered letters with a fine groove. |
| Matrix | Square LED-pixel letters. |
| Bitmap | Heavy pixel letters. |
| Torch | Heavy letters with a deep detached shadow. |
| Rally | A bold italic stencil. |
| Drift | Hand-drawn italic letters. |
| Syrup | Slim letters with long drips. |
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
| Sundae | Lighter bubble letters with an inline cut. |
| Fizz | Italic bubble letters. |
| Comet | Italic letters with a detached shadow. |
| Bulb | Small-bulb marquee letters. |
| Swirl | Rounded letters with fine candy stripes. |
| Gem | Heavy chamfered letters with a deep groove. |
| Sterling | Italic engraved letters. |
| Shutter | A condensed striped sans. |
| Signal | A bold italic glitch sans. |
| Inkwell | Pointed-pen copperplate: swelling downstrokes, hairline upstrokes and a curled exit on every letter. |
| Flourish | A tall, airy pointed-pen script with high contrast and long hairline curls. |
| Sonnet | An upright modern calligraphy with soft, round swells and quiet curls, for invitations and stationery. |
| Ribbon | A heavy brush script with fat downstrokes and quick, thin turns, made for labels and merch. |
| Vellum | Italic broad-nib hand with a slanted pen, chiselled ends and a small exit flick. |
| Scribe | An upright broad-nib book hand with a flat pen and steady, even rhythm. |
| Parchment | A light, quick broad-nib italic, like notes from an old letter. |
| Cathedral | Blackletter with broken, faceted curves and diamond dots, cut with a wide pen. |
| Abbey | A lighter, narrower blackletter for labels, beer and tattoo-style lettering. |
| Avenue | A tall condensed sans with even strokes for posters, signs and headlines. |
| Boulevard | An italic high-contrast serif with ball ends and fine hairlines, for fashion and editorial. |
| Granite | A black, wide slab serif that hits hard on posters and packaging. |
| Pylon | A tall stencil sans with clean cuts through every stroke, like crate and road markings. |
| Marble | A wide inline sans with a fine line carved down every stroke. |
| Velvet | A soft, wide rounded sans with a friendly, cushioned weight. |
| Circuit | Letters traced in small, tight dots like an LED sign. |
| Mosaic | Fine pixel letters on a small grid with clean gaps between the tiles. |
| Lattice | A bold outline filled with fine diagonal hatching, like an engraved print. |
| Echo | A rounded sans repeated in a long, stepped shadow that trails off to one side. |
| Ember | A heavy, worn sans with a scorched, speckled print texture. |

</details>

## Setup

This is for working on your own computer. To put the site online, see [Hosting](#hosting).

You need Python 3, Node 22 or newer, and Docker.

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
- `frontend/src/constants/catalog.json`: each font's slug, family, description, category and character count, the same fields the public API returns. The frontend build uses it to pre-render pages. Commit it with the previews.
- `fontlab/proofs/<slug>.svg`: a test sheet of every character.

`manage.py import_fonts` loads `manifest.json` into the database and removes fonts that are no longer in it. Run it again after rebuilding the fonts.

`npm run build` in `frontend/` then builds the site in three steps:

1. `vite build`: the app, into `dist/`.
2. `vite build --ssr src/entry-server.jsx`: a server copy of the app, into `dist-server/`.
3. `node scripts/prerender.js`: renders every page to real HTML with its own title, description, canonical link, Open Graph tags and structured data, and writes it into `dist/`. It also writes `sitemap.xml`, `robots.txt` and a 1200×630 share image for each font and for the home page (`dist/og/`), then deletes `dist-server/`.

In the browser, React picks up the pre-rendered HTML (`hydrateRoot`) instead of drawing the page again. The dashboard is not pre-rendered.

## Pages and SEO

| Path | Page |
|---|---|
| `/` | The shop. |
| `/fonts/<slug>` | One font: its description, previews, related fonts and the bundle. Shop cards link here and open the quick-view modal on a plain click. |
| `/fonts/<category>` | Every font in one category (`sans`, `serif`, `rounded`, `hand-drawn`, `calligraphy`, `outline`, `retro`, `textured`, `tech`). |
| `/licence`, `/privacy`, `/terms` | Legal pages. |
| `/dashboard` | The owner dashboard. Marked `noindex` and blocked in `robots.txt`. |

Any other path gets the pre-rendered `404.html` with a real 404 status, and paths ending in `/` redirect to the same path without it.

Font slugs and category keys share `/fonts/`, so a font can never be named like a category. The build stops if two pages would share a path.

The price in the structured data and descriptions comes from `BUNDLE_OFFER` in `frontend/src/constants/seo.js`, because the pre-rendered pages can't read the database. If you change the bundle price on the dashboard, change it there too and redeploy.

After a deploy, check a page's link preview with the [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/) and its structured data with Google's [Rich Results Test](https://search.google.com/test/rich-results). Add the site to [Google Search Console](https://search.google.com/search-console) and [Bing Webmaster Tools](https://www.bing.com/webmasters), and submit `https://lettermill.shop/sitemap.xml` in both.

## Selling a font

1. In Polar, create a one-time product for the font and add its zip (download it from the font's ZIP button on the dashboard) as a file download benefit.
2. Copy the product's checkout link into that font's **Sales settings** on the dashboard, and set the price shown in the shop. The shop shows **Coming soon** for a font until its link is saved.

## Checks

- `env/bin/python manage.py test account catalog --noinput` in `backend/kislapProj/` (with the database running)
- `npm run build` in `frontend/`

## Hosting

The live site is https://lettermill.shop. It runs on one server with Docker, using `docker-compose.yml` in the repo root, behind the server's existing [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/). Cloudflare handles HTTPS.

| Service | What it does |
|---|---|
| `web` | nginx with the built frontend, on `127.0.0.1:8090` (`WEB_PORT`). Serves the shop, sends `/api/` to the backend and redirects `www.` to the bare domain. Its config is in `frontend/nginx/`. |
| `backend` | Django with gunicorn. Runs the migrations every time it starts. |
| `db` | PostgreSQL, saved in the `pgdata` volume. |
| `redis` | Login attempt limits, shared by the gunicorn workers. |
| `fontlab` | Not always running. `docker compose run --rm --build fontlab` builds the fonts into the `private` volume, which the backend reads (read-only). `--build` matters: the image holds a copy of the code, and `docker compose build` skips it because it is in the `tools` profile. |

`web` listens only on the server's `127.0.0.1`, so the only way in from outside is the tunnel. nginx passes Cloudflare's `CF-Connecting-IP` to Django as `X-Real-IP`, and the login limits use it. The built font files never leave the server: they aren't in git and aren't in any image.

### First deploy

1. On the server:

```sh
git clone https://github.com/justinecua/lettermill-shop.git lettermill
cd lettermill
cp .env.example .env            # then fill in SECRET_KEY and DB_PASSWORD
docker compose up -d --build
docker compose run --rm --build fontlab
docker compose exec backend python manage.py import_fonts
docker compose exec backend python manage.py create_owner <username> <email>
```

For `SECRET_KEY` and `DB_PASSWORD`, use long random values such as `openssl rand -hex 32`. If port 8090 is taken on the server, set another `WEB_PORT` in `.env`.

2. Add `lettermill.shop` and `www.lettermill.shop` to the tunnel, both pointing to `http://localhost:8090`. Delete any old `A` records for these two names first.
   - **Tunnel managed in the Cloudflare dashboard:** in **Zero Trust → Networks → Tunnels**, open the tunnel and add the two public hostnames. Cloudflare adds the DNS records.
   - **Tunnel managed with a `config.yml`:** add these rules above the final `- service: http_status:404` rule, then run `cloudflared tunnel route dns <tunnel> lettermill.shop` and the same for `www.lettermill.shop`, and restart `cloudflared`.

```yaml
  - hostname: lettermill.shop
    service: http://localhost:8090
  - hostname: www.lettermill.shop
    service: http://localhost:8090
```

3. In the domain's **SSL/TLS** settings in Cloudflare, turn on **Always Use HTTPS**.

### Updating

```sh
git pull
docker compose up -d --build
```

If the fonts changed, rebuild and reload them too:

```sh
docker compose run --rm --build fontlab
docker compose exec backend python manage.py import_fonts
```

Then download the new zips from the dashboard and replace them in Polar.

### Backups

The database holds the owner accounts, prices and checkout links. Save it with:

```sh
docker compose exec db sh -c 'pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB"' > lettermill.sql
```

### Connecting Polar

1. In Polar's organization settings, set the website to `https://lettermill.shop`.
2. Follow [Selling a font](#selling-a-font). Download each zip from `https://lettermill.shop/dashboard`.

The site must stay at the root of its domain. Never serve the `private` volume or `backend/private/` as static files: only the API reads them. Keep the `web` port bound to `127.0.0.1`: everything should come through Cloudflare.

## Licence

The font licence that buyers receive is in `fontlab/constants/samples.py` and on the shop's licence page. The built font files (`backend/private/`) are not in this repository.
