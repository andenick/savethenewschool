# Static site

Plain HTML, CSS and JavaScript pages, served as they are (GitHub Pages). Older versions of the site are kept in the `old*` folders.

## Setup

No install step: there is nothing to build.

1. `cp .env.example .env` (the file holds no required variable).
2. `python scripts/check_setup.py` (prints `setup check: passed`).
3. Open `index.html` in a browser, or run `python -m http.server` in this folder.

`paths.py` is the one place that would resolve any location outside the repository; at present none is needed.
