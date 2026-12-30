# DataForge AI

A browser-based data cleaning workbench with a built-in arcade game that generates real session data. The current prototype uses deterministic rules and requires no AI service, account, or API key.

## Try it

Open **index.html** in a modern browser. If local HTML is restricted, run `python -m http.server 8000 --bind 127.0.0.1` from this directory and visit http://127.0.0.1:8000.

1. Start with the bundled orders example. There are 12 rows, two missing cells and one duplicate.
2. Enable **Drop incomplete rows** and **Remove duplicate rows**. Nine rows remain. Reset restores the original data.
3. Inspect completeness, distinct counts and numeric means. Click a record header to sort. Search and sorting only affect the preview.
4. Download the cleaned CSV or JSON and the audit report.
5. Open **Packet Run**. Use the arrow keys or tap to move. Catch diamonds and avoid bugs. Space pauses the game. After the round, choose **Inspect run data** and search for "missed" to find dropped packets.

## How it works

All styling, parsing, transformations, rendering and game logic live in index.html. Each edit recomputes from the original rows in order of trimming, dropping, filling and exact deduplication. Blank means empty or whitespace only. Numeric means ignore blanks. The game records elapsed seconds, lane, packet type, outcome, cumulative score and lives.

## Limits and privacy

- UTF-8 comma-separated files with unique headers or JSON arrays of flat objects. Maximum 2 MB, 100 columns and 250,000 cells. Use smaller inputs on mobile.
- All values become text. Null and missing keys become empty strings. Quote long identifiers in JSON to preserve precision. CSV export prefixes some formula-like strings with an apostrophe. Review untrusted data before opening in spreadsheet software.
- Data stays in browser memory. Importing, loading the demo or inspecting a run replaces the current table. Export before switching. Refresh clears the session.

## Development

The app has no runtime dependencies. For the optional smoke test, install Python 3 and Playwright with `python -m pip install playwright`, then `python -m playwright install chromium` and `python test.py`. The test uses an installed Linux Chromium if available.

To publish through GitHub Pages select Settings → Pages → Deploy from a branch → main → /(root). Keep private datasets out of your repository.

## Roadmap

- Add per-column validation and downloadable rejected rows.
- Support saved transformation recipes and replay across files.
- Explore optional, user-approved AI suggestions with a preview before applying edits.

Contributions are welcome. Include an example with synthetic data and a regression test for parser changes.
