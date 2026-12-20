"""Build the academic website's publication page from public ORCID works."""

import argparse
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

from translate_profile import build_persian_pages

ORCID_ID = "0000-0002-3248-0462"
ORCID_PROFILE = f"https://orcid.org/{ORCID_ID}"
WORKS_URL = f"https://pub.orcid.org/v3.0/{ORCID_ID}/works"
PUBLICATION_TYPES = {
    "book": "Book",
    "book-chapter": "Book chapter",
    "conference-abstract": "Conference abstract",
    "conference-paper": "Conference paper",
    "conference-poster": "Conference poster",
    "conference-proceedings": "Conference proceedings",
    "dissertation-thesis": "Thesis",
    "edited-book": "Edited book",
    "journal-article": "Journal article",
    "journal-issue": "Journal issue",
    "magazine-article": "Magazine article",
    "manual": "Manual",
    "monograph": "Monograph",
    "newspaper-article": "Newspaper article",
    "preprint": "Preprint",
    "report": "Report",
    "review": "Review",
    "working-paper": "Working paper",
}


def sorted_publications(record):
    publications = []
    seen_dois = set()
    for group in record["group"]:
        summaries = [
            work for work in group["work-summary"]
            if work["type"] in PUBLICATION_TYPES and work.get("title")
        ]
        if not summaries:
            continue
        work = max(summaries, key=lambda item: int(item.get("display-index") or 0))
        title = work["title"]["title"]["value"]
        date = work.get("publication-date") or {}
        date_key = tuple(
            int((date.get(part) or {}).get("value") or 0)
            for part in ("year", "month", "day")
        )
        identifiers = (work.get("external-ids") or {}).get("external-id", [])
        doi = next(
            (item["external-id-value"].strip() for item in identifiers
             if item["external-id-type"] == "doi"
             and item.get("external-id-relationship") == "self"
             and re.fullmatch(r"10\.\d+/\S+", item.get("external-id-value", "").strip())),
            "",
        )
        if doi and doi.lower() in seen_dois:
            continue
        if doi:
            seen_dois.add(doi.lower())
        journal = (work.get("journal-title") or {}).get("value")
        metadata = " · ".join(filter(None, (
            journal or PUBLICATION_TYPES[work["type"]],
            str(date_key[0]) if date_key[0] else "",
        )))
        url = (work.get("url") or {}).get("value") or ""
        if doi:
            url = f"https://doi.org/{quote(doi, safe='/')}"
        else:
            parts = urlsplit(url)
            if parts.scheme not in {"http", "https"} or not parts.hostname:
                url = ""
        publications.append((date_key, title, metadata, url))
    if not publications:
        raise ValueError("ORCID returned no public publications")
    publications.sort(key=lambda item: item[1].casefold())
    publications.sort(key=lambda item: item[0], reverse=True)
    return publications


def publication_rows(publications, heading):
    rows = []
    for _, title, metadata, url in publications:
        label = f"Read {title}"
        link = (
            f'<a class="paper-link" href="{escape(url)}" aria-label="{escape(label)}">View publication ↗</a>'
            if url else ""
        )
        row = (
            f'<li><div><{heading} dir="auto">{escape(title)}</{heading}>'
            f'<p>{escape(metadata)}</p></div>{link}</li>'
        )
        rows.append(f"        {row}")
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site_dir", type=Path)
    parser.add_argument("--works", type=Path, help="Read a saved ORCID API response")
    args = parser.parse_args()

    if args.works:
        record = json.loads(args.works.read_text(encoding="utf-8"))
    else:
        request = Request(WORKS_URL, headers={"Accept": "application/vnd.orcid+json"})
        with urlopen(request, timeout=30) as response:
            record = json.load(response)

    publications = sorted_publications(record)
    rows = publication_rows(publications, "h2")
    selected_rows = publication_rows(publications[:5], "h3")
    homepage_path = args.site_dir / "index.html"
    homepage = homepage_path.read_text(encoding="utf-8")
    homepage, replacements = re.subn(
        r'(<ul class="papers" id="selected-publications">).*?(</ul>)',
        lambda match: f"{match[1]}\n{selected_rows}\n      {match[2]}",
        homepage,
        flags=re.DOTALL,
    )
    if replacements != 1:
        raise ValueError("Expected one selected publications list on the homepage")
    theme = homepage.split("<style>", 1)[1].split("</style>", 1)[0]
    html = f"""<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Publications by Afshin Fouladi Semnan, from the public ORCID record.">
  <link rel="canonical" href="https://afshinfs.github.io/publications/">
  <link rel="alternate" hreflang="en" href="https://afshinfs.github.io/publications/">
  <link rel="alternate" hreflang="fa" href="https://afshinfs.github.io/fa/publications/">
  <title>All publications | Afshin Fouladi</title>
  <style>{theme}
    .publication-list h1{{font-size:clamp(2.5rem,6vw,4rem);letter-spacing:-.045em}}
    .orcid-profile-mark{{vertical-align:-.15em;margin-inline-end:.3em}}
    .publication-list .papers h2{{font:700 1.12rem/1.4 system-ui,sans-serif;letter-spacing:normal}}
  </style>
  <script src="/assets/color-theme.js"></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <div class="wrap nav">
      <a class="brand" href="../">Afshin Fouladi</a>
      <nav aria-label="Main navigation"><a href="../#publications">Recent Publications</a><a class="language-switch" href="../fa/publications/" lang="fa" hreflang="fa">فارسی</a><button id="theme-toggle" type="button" hidden><span aria-hidden="true"></span></button></nav>
    </div>
  </header>
  <main class="wrap publication-list" id="main">
    <section class="section" aria-labelledby="title">
      <div class="section-head">
        <h1 id="title">All publications</h1>
        <p>Publications listed on <a href="{ORCID_PROFILE}"><img class="orcid-profile-mark" src="/assets/orcid-mark.png" alt="" width="16" height="16">Afshin Fouladi Semnan’s ORCID profile</a>.</p>
      </div>
      <ul class="papers" role="list">
{rows}
      </ul>
    </section>
  </main>
  <footer><div class="wrap"><span>Afshin Fouladi · Melbourne, Australia</span><div class="footer-profiles">
      <a href="https://github.com/afshinfs" aria-label="GitHub" title="GitHub"><img src="/assets/github-mark.png" alt="" width="28" height="28"></a>
      <a href="https://suno.com/@afshinf" aria-label="Suno" title="Suno"><img src="/assets/suno-mark.png" alt="" width="28" height="28"></a>
      <a href="https://www.linkedin.com/in/afshin-fouladi/" aria-label="LinkedIn" title="LinkedIn"><img src="/assets/linkedin-mark.png" alt="" width="28" height="28"></a>
      <a href="https://x.com/AfshinSemnan" aria-label="X" title="X"><img src="/assets/x-mark.png" alt="" width="28" height="28"></a>
    </div></div></footer>
</body>
</html>
"""
    output = args.site_dir / "publications" / "index.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html, encoding="utf-8")
    homepage_path.write_text(homepage, encoding="utf-8")
    build_persian_pages(args.site_dir)


if __name__ == "__main__":
    main()
