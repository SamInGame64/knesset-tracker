# Knesset Tracker
An unofficial English guide to Israel's parliament: MKs, votes, bills, committees, ministries and news.

- `app/` is the site itself: plain HTML, CSS, JavaScript and JSON.
- `data/` is the official data it's built from. `content/` and the `*_en.json` files hold the English.
- `REFRESH.md` explains how to update it. Start with `python3 refresh.py all`.

To view it: `python3 -m http.server 8765 --directory app`
