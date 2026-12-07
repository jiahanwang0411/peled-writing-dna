#!/usr/bin/env python3
"""Audit a PeLED manuscript draft against deterministic writing-DNA warning rules."""

import argparse
import json
import re
from pathlib import Path

HYPE = ["unprecedented", "revolutionary", "world-leading", "game-changing", "game changer", "perfect"]


def sentences(text):
    flat = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", flat) if len(s.split()) >= 5]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--article-type", default="research-article", choices=["research-article", "review", "perspective"])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    text = args.draft.read_text(encoding="utf-8")
    sents = sentences(text)
    words = re.findall(r"[A-Za-z]+(?:[-’'][A-Za-z]+)*", text)
    issues = []

    def add(code, message, excerpt=""):
        issues.append({"code": code, "message": message, "excerpt": excerpt[:280]})

    for sentence in sents:
        length = len(sentence.split())
        if length > 60:
            add("long-sentence", f"Sentence has {length} words; consider one logical center or split it.", sentence)
        lower = sentence.lower()
        for term in HYPE:
            if term in lower:
                add("promotional-language", f"Replace or justify promotional term: {term}.", sentence)
        if ("record" in lower or "state-of-the-art" in lower) and not re.search(r"\d", sentence):
            add("unbenchmarked-superlative", "Record/state-of-the-art claim needs a metric and literature benchmark.", sentence)
        if re.search(r"\bI\s+(?:demonstrate|report|show|present|developed|investigated)\b", sentence):
            add("first-person-singular", "Prefer first-person plural or an inanimate scientific subject.", sentence)

    if args.article_type == "research-article":
        if not re.search(r"\bcontrol\b|\b pristine\b|\breference device\b", text, re.I):
            add("missing-control", "No explicit control/pristine/reference device language detected; verify the comparison logic.")
        if not re.search(r"\baverage\b|\bstatistics\b|\breproducib|\bbox plot\b|\bhistogram\b|\bdevice count\b|\bdevice-to-device\b|\b\d+\s+devices\b", text, re.I):
            add("missing-reproducibility", "No average/statistics/device-count/reproducibility language detected; verify robustness evidence.")
        if not re.search(r"\bEQE\b|\befficiency\b", text, re.I):
            add("missing-efficiency-metric", "No EQE/efficiency metric detected; check whether the draft needs one.")
        if not re.search(r"\bstability\b|\blifetime\b|\boperational\b", text, re.I):
            add("missing-stability-boundary", "No stability/lifetime/operational boundary detected; state it or explain why it is out of scope.")

    if sents and not re.search(r"\bfig(?:ure)?\.?\s*\d|\btable\s*\d", text, re.I):
        add("missing-visual-evidence-link", "No figure/table callout detected; link claims to specific visual evidence where applicable.")

    result = {
        "draft": str(args.draft.resolve()),
        "article_type": args.article_type,
        "words": len(words),
        "sentences": len(sents),
        "mean_sentence_words": round(len(words)/len(sents), 1) if sents else 0,
        "issues": issues,
        "note": "These are heuristic warnings, not a scientific validity judgment. Review them against the actual evidence and target journal.",
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Words: {result['words']}; sentences: {result['sentences']}; mean sentence: {result['mean_sentence_words']} words")
        if not issues:
            print("No heuristic warnings.")
        for issue in issues:
            print(f"- [{issue['code']}] {issue['message']} {issue['excerpt']}")
        print(result["note"])


if __name__ == "__main__":
    main()
