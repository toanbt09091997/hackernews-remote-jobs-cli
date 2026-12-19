#!/usr/bin/env python3
r"""Zero-dependency Hacker News 'Who Is Hiring' Remote Jobs & Show HN CLI (Python stdlib only)."""
import argparse
import html
import json
import re
import urllib.parse
import urllib.request

ALGOLIA = "https://hn.algolia.com/api/v1/search_by_date"
EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
URL_RE = re.compile(r"https?://[^\s<>\"')]+")


def fetch_algolia(params: dict):
    req = urllib.request.Request(
        f"{ALGOLIA}?{urllib.parse.urlencode(params)}",
        headers={"User-Agent": "HnRemoteJobsCli/1.0", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def clean_html(raw: str) -> str:
    txt = re.sub(r"<p>", "\n", raw or "", flags=re.I)
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    return re.sub(r"\s+", " ", txt).strip()


def fetch_jobs(mode: str, query: str, limit: int):
    if mode == "who_is_hiring":
        threads = fetch_algolia({"query": "Who is hiring", "tags": "story,author_whoishiring", "hitsPerPage": "5"}).get("hits", [])
        latest = next((t for t in threads if "who is hiring" in (t.get("title") or "").lower()), threads[0] if threads else None)
        if not latest:
            return []
        story_id = str(latest["objectID"])
        params = {"tags": f"comment,story_{story_id}", "hitsPerPage": str(min(max(limit * 3, 20), 100))}
        if query:
            params["query"] = query
        hits = fetch_algolia(params).get("hits", [])
        out = []
        for h in hits:
            if str(h.get("parent_id")) != story_id:
                continue
            text = clean_html(h.get("comment_text") or "")
            out.append({
                "thread": latest.get("title"),
                "createdAt": h.get("created_at", ""),
                "author": h.get("author", ""),
                "isRemote": bool(re.search(r"\bremote\b", text, re.I)),
                "emails": list(dict.fromkeys(EMAIL_RE.findall(text)))[:5],
                "urls": list(dict.fromkeys(URL_RE.findall(text)))[:5],
                "hnUrl": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                "summary": text[:350],
            })
            if len(out) >= limit:
                break
        return out

    params = {"tags": "show_hn", "hitsPerPage": str(min(max(limit, 1), 100)), "numericFilters": "points>=5"}
    if query:
        params["query"] = query
    hits = fetch_algolia(params).get("hits", [])
    return [
        {
            "createdAt": h.get("created_at", ""),
            "title": h.get("title", ""),
            "author": h.get("author", ""),
            "points": h.get("points", 0),
            "comments": h.get("num_comments", 0),
            "url": h.get("url") or "",
            "hnUrl": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
        }
        for h in hits[:limit]
    ]


def main():
    p = argparse.ArgumentParser(description="Search Hacker News Who Is Hiring remote jobs & Show HN launches.")
    p.add_argument("--mode", choices=["who_is_hiring", "show_hn"], default="who_is_hiring")
    p.add_argument("--query", default="remote", help="Keyword filter (e.g. remote, Python, TypeScript, AI, Rust)")
    p.add_argument("--limit", type=int, default=10)
    args = p.parse_args()
    print(json.dumps(fetch_jobs(args.mode, args.query, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
