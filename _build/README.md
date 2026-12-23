# Site build

The HTML pages in the repository root are generated. Edit the sources here, then run:

    python3 _build/build.py

- `scopus_pubs.py` holds the publication list. `S` is conference papers, `CH` is book chapters, and `BEST` is the DOI of the Best Paper. Only Scopus-indexed documents belong here (Scopus author ID 60161177100).
- Each entry is `(title, authors, series, book, pages, year, doi, tags)`. Titles, authors, pages and DOIs come from Crossref; the year follows Scopus.
- Tags must come from: Vision, RL, Federated, Trustworthy AI, NLP and GenAI, Health, Environment, Security, Efficient ML, Robotics, Education.
- `build.py` holds the page text and layout. `site.css`, `site.js` and `photo.jpg` in the root are edited by hand.

Folders starting with `_` are not published by GitHub Pages.

`last_sync.txt` holds the time of the last completed weekly Scopus check (Taiwan time). The weekly task reads it to decide whether a check is still due.
