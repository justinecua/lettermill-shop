# Lettermill backend

Django + PostgreSQL API with raw SQL. It uses the same structure as goodFood and Pamasko Map, with one function per file. To set it up, see the main `README.md`.

## Files in an app

| File | What goes in it |
|---|---|
| `urls.py` | The endpoints. Their order sets the order in the files below. |
| `views.py` | Thin DRF views: pass the request to a function from `queries.py` and return its dict. Attempt limits are also checked here. |
| `queries.py` | Re-exports the functions that views, commands and authentication use from `services/`. |
| `services/` | One endpoint function or helper per file. |
| `sql.py` | Every raw SQL query, as a named constant. |
| `validators.py` | Re-exports the input checks (`clean_*`) from `checks/`. |
| `checks/` | One input check per file. |
| `messages.py` | The app's error messages. |
| `models.py`, `migrations/` | Database tables. App code doesn't use the Django ORM for queries. |
| `management/commands/` | `create_owner` (account) and `import_fonts` (catalog). |
| `tests.py` | Tests for the app. |

`account/` also has `auth.py` (`PublicView` and `SignedInView`), `authentication.py` (login tokens) and `limits/` (login attempt limits). `catalog/options.py` has the font file types and the starting price for new fonts.

Shared by every app:

- `kislapProj/db.py`: `fetch_one`, `fetch_all`, `fetch_value`, `execute`, `fail_duplicate`, `@endpoint`
- `kislapProj/validators.py`: `Invalid`, `fail`, `require`, `clean_text`
- `kislapProj/parsers.py`: only accepts JSON objects

## Endpoints

All of these use `POST` and JSON, except the health check.

| Path | Body | Success response |
|---|---|---|
| `/api/login/` | `username` (username or email), `password` | `access`, `refresh`, `user` |
| `/api/logout/` | `refresh` | `message` |
| `/api/refresh-token/` | `refresh` | `access` |
| `/api/my-account/` (login needed) | None | `user` |
| `/api/get-fonts/` | None | `fonts`, each with its price and checkout link, but no file names or sizes |
| `/api/dashboard/` (login needed) | None | `fonts`, each with `files` (`name`, `size`) |
| `/api/save-font/` (login needed) | `slug`, `price_label`, `checkout_url` (`https://…` or empty) | `font` |
| `/api/font-file/` (login needed) | `slug`, `kind` (`otf`, `ttf`, `woff2` or `zip`) | The file; `zip` is the buyer download |
| `GET /api/health/` | None | `ok` |

Validation and login errors return `{"error": "..."}` with status 200. `session_ended: true` means the user must log in again. `not_found: true` means the font doesn't exist. Missing or invalid access tokens return 401 and bodies that aren't JSON objects return 400; both put the message in `detail`. File endpoints answer with the file and `Content-Disposition`, or with the same JSON errors.

## Accounts

- There is no sign-up endpoint. `manage.py create_owner <username> <email>` asks for the password twice and makes an owner account. Usernames and emails are unique whatever their letter case.
- Each name can fail to log in 10 times and each IP 50 times per 15 minutes.

## Fonts

- `import_fonts` reads `PRIVATE_DIR/fonts/manifest.json`, checks it with `clean_manifest`, creates or updates every font, and deletes fonts that aren't in the manifest, all in one transaction. New fonts start at `STARTING_PRICE`. Running it again keeps each font's price and checkout link.
- File names in the manifest must be plain names (letters, numbers, `.`, `_`, `-`). Every file is opened through `private_file`, which refuses paths outside `PRIVATE_DIR`.
- `get_fonts` is public: it returns each font's name, description, price and checkout link, never file names or IDs.
