# Knesset Tracker
**https://knessettracker.com**

An unofficial English guide to Israel's parliament: MKs, votes, bills, committees, ministries and news.

- `app/` is the site itself: plain HTML, CSS, JavaScript and JSON.
- `data/` is the official data it's built from. `content/` and the `*_en.json` files hold the English.
- `REFRESH.md` explains how to update it. Start with `python3 refresh.py all`.

To view it: `python3 -m http.server 8765 --directory app`

## Good to know
- Unofficial and not connected to the Knesset or any party. The English is written by AI and may contain mistakes.
- Found one? [Open an issue](https://github.com/SamInGame64/knesset-tracker/issues/new) with a link to a source.
- MK portraits come from the [Knesset website](https://main.knesset.gov.il/en/About/Pages/termsofuse.aspx), which allows non-commercial, non-political use with credit. Eight come from Wikimedia Commons under CC BY-SA 4.0; `data/photo_credits.json` lists them. These photos are not ours to license to you.

## Running it
- `/admin/` shows visitor numbers and whether everything works. The page is public but holds no numbers: they need the owner's read-only GoatCounter key, which stays in the owner's browser. A password screen keeps casual visitors out.
- `app/counter.js` counts visits without cookies, and only on knessettracker.com.
- `check_live.py` looks at the live site from outside. GitHub runs it every morning and emails the owner if it fails.
