Source for www.esyacapital.com

- build.py generates every page. Run it from a working folder laid out as:
    work/build.py
    work/site/assets/  (copy the live /assets folder here; styles.css is also kept in _src/)
  then `python3 build.py` writes the pages into work/site/.
- Copy work/site/* to the repository root (keep CNAME, .nojekyll and _src/), commit and push.
- Live opportunities: edit SELL / BUY in build.py. Only "glimpse" and "show" values are published; "locked" holds labels only.
- Insights: append to INSIGHTS in build.py. Every fact must link to its primary source.
