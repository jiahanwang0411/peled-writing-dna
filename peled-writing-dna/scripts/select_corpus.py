#!/usr/bin/env python3
"""Select recent PeLED exemplars from corpus-metadata.csv using only the standard library."""

import argparse
import csv
import json
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--article-type", default="research-article", choices=["research-article", "review", "perspective", "any"])
    parser.add_argument("--tags", default="", help="Comma-separated topic tags from corpus-metadata.csv")
    parser.add_argument("--query", default="", help="Optional words matched against title and tags")
    parser.add_argument("--count", type=int, default=5)
    return parser.parse_args()


def main():
    args = parse_args()
    root = args.skill_root.resolve()
    tags = [tag.strip() for tag in args.tags.split(",") if tag.strip()]
    query = args.query.strip().lower()
    with (root / "references" / "corpus-metadata.csv").open(encoding="utf-8-sig") as handle:
        records = list(csv.DictReader(handle))
    for position, record in enumerate(records, 1):
        record["index"] = int(record.get("source_file", f"{position:03d}.md")[:3])
        record["topic_tags"] = [tag.strip() for tag in record.get("topic_tags", "").split(";") if tag.strip()]
    if not records:
        raise SystemExit("No metadata found in references/corpus-metadata.csv")
    pool = records if args.article_type == "any" else [r for r in records if r["article_type"] == args.article_type]
    if not pool:
        raise SystemExit(f"No papers found for article type: {args.article_type}")

    def tag_matches(record):
        return [tag for tag in tags if tag in record["topic_tags"]]

    def query_matches(record):
        if not query:
            return True
        haystack = (record["title"] + " " + " ".join(record["topic_tags"])).lower()
        return all(term in haystack for term in query.split())

    candidates = [r for r in pool if (not tags or tag_matches(r)) and query_matches(r)]
    fallback = not candidates
    if fallback:
        candidates = list(pool)

    def sort_key(record):
        return record.get("date", ""), len(tag_matches(record)), record["title"]

    candidates.sort(key=sort_key, reverse=True)
    selected = candidates[:max(0, args.count)]
    if len(selected) < args.count:
        fallback = True
        chosen = {r["index"] for r in selected}
        fillers = sorted((r for r in pool if r["index"] not in chosen), key=sort_key, reverse=True)
        selected.extend(fillers[:args.count-len(selected)])

    output = {
        "criteria": {"article_type": args.article_type, "tags": tags, "query": query, "count": args.count},
        "fallback_used": fallback,
        "instruction": "Read available raw papers in full. If full_text_available is false, obtain the paper lawfully via DOI or ask the user to provide it; never claim to have read missing full texts.",
        "selected": [
            {
                "index": r["index"],
                "title": r["title"],
                "date": r["date"],
                "doi": r.get("doi", ""),
                "article_type": r["article_type"],
                "matched_tags": tag_matches(r),
                "topic_tags": r["topic_tags"],
                "relative_path": f'references/raw/{r["source_file"]}',
                "absolute_path": str((root / "references" / "raw" / r["source_file"]).resolve()),
                "full_text_available": (root / "references" / "raw" / r["source_file"]).is_file(),
            }
            for r in selected
        ],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
