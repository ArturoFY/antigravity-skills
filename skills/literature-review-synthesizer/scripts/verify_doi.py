#!/usr/bin/env python3
"""Verify academic DOIs and search real paper metadata via Crossref and OpenAlex.

Zero external dependencies (Python 3 stdlib only). Prevents hallucinated citations
by fetching authoritative authors, title, year, venue, volume/issue/pages, and DOI.

Examples:
    python3 verify_doi.py --doi 10.1109/5.771073
    python3 verify_doi.py --file dois.txt --format apa7
    python3 verify_doi.py --search "software quality ISO 25010" --limit 5 --format ieee
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = "AntigravitySkills-VerifyDOI/1.0 (mailto:research-tools@example.org)"


def http_get_json(url: str, timeout: int = 15) -> dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def normalize_doi(raw: str) -> str:
    doi = raw.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:", "DOI:"):
        if doi.lower().startswith(prefix.lower()):
            doi = doi[len(prefix) :].strip()
    return doi.rstrip(".")


def extract_crossref_record(msg: dict[str, Any]) -> dict[str, Any]:
    authors = []
    for a in msg.get("author", []):
        family = (a.get("family") or "").strip()
        given = (a.get("given") or "").strip()
        if family or given:
            authors.append({"family": family, "given": given})

    year = None
    for date_key in ("published-print", "published-online", "issued", "created"):
        parts = msg.get(date_key, {}).get("date-parts", [])
        if parts and parts[0] and parts[0][0]:
            year = int(parts[0][0])
            break

    titles = msg.get("title") or []
    venues = msg.get("container-title") or []
    return {
        "verified": True,
        "source": "crossref",
        "doi": msg.get("DOI", ""),
        "type": msg.get("type", ""),
        "title": titles[0] if titles else "",
        "authors": authors,
        "year": year,
        "venue": venues[0] if venues else "",
        "volume": msg.get("volume", ""),
        "issue": msg.get("issue", ""),
        "page": msg.get("page", ""),
        "publisher": msg.get("publisher", ""),
        "url": f"https://doi.org/{msg.get('DOI', '')}" if msg.get("DOI") else "",
    }


def lookup_doi(doi: str) -> dict[str, Any]:
    clean = normalize_doi(doi)
    url = f"https://api.crossref.org/works/{urllib.parse.quote(clean, safe='')}"
    try:
        data = http_get_json(url)
        return extract_crossref_record(data["message"])
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {"verified": False, "doi": clean, "error": "DOI not found in Crossref (HTTP 404)"}
        return {"verified": False, "doi": clean, "error": f"HTTP {exc.code}: {exc.reason}"}
    except Exception as exc:
        return {"verified": False, "doi": clean, "error": str(exc)}


def search_openalex(query: str, limit: int = 5, from_year: int | None = None) -> list[dict[str, Any]]:
    params = {
        "search": query,
        "per-page": str(max(1, min(limit, 25))),
        "sort": "relevance_score:desc",
    }
    if from_year:
        params["filter"] = f"from_publication_date:{from_year}-01-01"
    url = f"https://api.openalex.org/works?{urllib.parse.urlencode(params)}"
    data = http_get_json(url)
    results = []
    for item in data.get("results", []):
        authors = []
        for auth in item.get("authorships", []):
            name = (auth.get("author", {}).get("display_name") or "").strip()
            if name:
                parts = name.split()
                family = parts[-1]
                given = " ".join(parts[:-1])
                authors.append({"family": family, "given": given})
        raw_doi = item.get("doi") or ""
        doi = normalize_doi(raw_doi) if raw_doi else ""
        loc = item.get("primary_location") or {}
        source_obj = loc.get("source") or {}
        biblio = item.get("biblio") or {}
        first_p = biblio.get("first_page") or ""
        last_p = biblio.get("last_page") or ""
        page = f"{first_p}-{last_p}" if first_p and last_p else first_p
        results.append(
            {
                "verified": True,
                "source": "openalex",
                "doi": doi,
                "type": item.get("type", ""),
                "title": item.get("title") or "",
                "authors": authors,
                "year": item.get("publication_year"),
                "venue": source_obj.get("display_name") or "",
                "volume": biblio.get("volume") or "",
                "issue": biblio.get("issue") or "",
                "page": page,
                "cited_by_count": item.get("cited_by_count", 0),
                "url": f"https://doi.org/{doi}" if doi else (item.get("id") or ""),
            }
        )
    return results


def initials(given: str) -> str:
    tokens = [t for t in given.replace("-", " ").split() if t]
    return " ".join(f"{t[0].upper()}." for t in tokens)


def format_apa7(rec: dict[str, Any]) -> str:
    authors = rec.get("authors") or []
    formatted_authors = []
    for a in authors:
        ini = initials(a.get("given", ""))
        formatted_authors.append(f"{a['family']}, {ini}".strip(", "))
    if not formatted_authors:
        author_str = "[Autor no disponible]"
    elif len(formatted_authors) == 1:
        author_str = formatted_authors[0]
    elif len(formatted_authors) <= 20:
        author_str = ", ".join(formatted_authors[:-1]) + ", & " + formatted_authors[-1]
    else:
        author_str = ", ".join(formatted_authors[:19]) + ", ... " + formatted_authors[-1]

    year = rec.get("year") or "s. f."
    title = (rec.get("title") or "").rstrip(".")
    venue = rec.get("venue") or ""
    vol = rec.get("volume") or ""
    issue = rec.get("issue") or ""
    page = rec.get("page") or ""
    url = rec.get("url") or ""

    parts = [f"{author_str} ({year}). {title}."]
    if venue:
        v_str = f"*{venue}*"
        if vol:
            v_str += f", *{vol}*"
            if issue:
                v_str += f"({issue})"
        if page:
            v_str += f", {page}"
        parts.append(v_str + ".")
    if url:
        parts.append(url)
    return " ".join(parts)


def format_ieee(rec: dict[str, Any], index: int = 1) -> str:
    authors = rec.get("authors") or []
    formatted = []
    for a in authors:
        ini = initials(a.get("given", ""))
        formatted.append(f"{ini} {a['family']}".strip())
    if not formatted:
        author_str = "[Autor no disponible]"
    elif len(formatted) == 1:
        author_str = formatted[0]
    elif len(formatted) == 2:
        author_str = f"{formatted[0]} and {formatted[1]}"
    elif len(formatted) <= 6:
        author_str = ", ".join(formatted[:-1]) + ", and " + formatted[-1]
    else:
        author_str = f"{formatted[0]} et al."

    title = (rec.get("title") or "").rstrip(".")
    venue = rec.get("venue") or ""
    vol = rec.get("volume") or ""
    issue = rec.get("issue") or ""
    page = rec.get("page") or ""
    year = rec.get("year") or "n.d."
    doi = rec.get("doi") or ""

    segs = [f'[{index}] {author_str}, "{title},"']
    if venue:
        segs.append(f"*{venue}*,")
    if vol:
        segs.append(f"vol. {vol},")
    if issue:
        segs.append(f"no. {issue},")
    if page:
        segs.append(f"pp. {page},")
    segs.append(f"{year}.")
    if doi:
        segs.append(f"doi: {doi}.")
    return " ".join(segs)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify real academic DOIs (Crossref) or search papers (OpenAlex)."
    )
    parser.add_argument("--doi", action="append", help="DOI to verify (repeatable)")
    parser.add_argument("--file", help="Text file with one DOI per line")
    parser.add_argument("--search", help="Search query on OpenAlex")
    parser.add_argument("--from-year", type=int, help="Minimum publication year for --search")
    parser.add_argument("--limit", type=int, default=5, help="Max results for --search (default: 5)")
    parser.add_argument(
        "--format",
        choices=("summary", "apa7", "ieee", "json"),
        default="summary",
        help="Output format (default: summary)",
    )
    args = parser.parse_args()

    dois: list[str] = list(args.doi or [])
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            for line in fh:
                cleaned = line.strip()
                if cleaned and not cleaned.startswith("#"):
                    dois.append(cleaned)

    if not dois and not args.search:
        parser.error("Provide --doi, --file, or --search.")

    records: list[dict[str, Any]] = []
    for d in dois:
        records.append(lookup_doi(d))
    if args.search:
        try:
            records.extend(search_openalex(args.search, limit=args.limit, from_year=args.from_year))
        except Exception as exc:
            print(f"Error querying OpenAlex: {exc}", file=sys.stderr)
            return 1

    if args.format == "json":
        print(json.dumps(records, indent=2, ensure_ascii=False))
    else:
        for idx, rec in enumerate(records, start=1):
            if not rec.get("verified"):
                print(f"[UNVERIFIED] {rec.get('doi')}: {rec.get('error')}", file=sys.stderr)
                continue
            if args.format == "apa7":
                print(format_apa7(rec))
            elif args.format == "ieee":
                print(format_ieee(rec, index=idx))
            else:
                print(f"[{idx}] {rec['title']} ({rec['year']})")
                print(f"    Venue: {rec['venue'] or 'N/A'} | DOI: {rec['doi'] or 'N/A'}")
                print(f"    APA7:  {format_apa7(rec)}")
                print(f"    IEEE:  {format_ieee(rec, index=idx)}")

    unverified = [r for r in records if not r.get("verified")]
    return 1 if unverified else 0


if __name__ == "__main__":
    raise SystemExit(main())
