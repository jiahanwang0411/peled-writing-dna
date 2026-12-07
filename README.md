# PeLED Writing DNA

A portable Agent skill for drafting, revising, and auditing English perovskite light-emitting diode (PeLED) manuscripts. The writing rules were distilled from 100 top-journal papers published in 2021–2026.

## What is included

- A standard `peled-writing-dna/SKILL.md` entry point.
- Five layered Writing DNA guides covering language, structure, cognition, sources, and visual evidence.
- Metadata for 100 papers: titles, authors, journals, years, DOI, article types, and topic tags.
- A manuscript blueprint and deterministic corpus-selection and draft-audit scripts.
- No third-party Python dependencies.

**No paper full texts or abstract excerpts are included.** The public distribution respects publisher and author copyright. Metadata alone is sufficient to use the DNA and draft-audit features. For the five-paper reading workflow, supply lawfully obtained full texts locally.

## Repository layout

```text
peled-writing-dna/
├── SKILL.md
├── references/
│   ├── Writing-DNA.md
│   ├── language-dna.md
│   ├── structure-patterns.md
│   ├── cognitive-framework.md
│   ├── visual-style-guide.md
│   ├── corpus-metadata.csv    # 100 metadata records
│   └── raw/                   # Add your own lawfully obtained papers
├── assets/
│   └── manuscript-blueprint.md
└── scripts/
    ├── select_corpus.py
    └── audit_draft.py
```

## Install

If your Agent supports `.skill` packages, package or import the `peled-writing-dna` directory according to that platform's instructions. Otherwise, copy this directory into the Agent's custom skills directory so that:

```text
<skills-directory>/peled-writing-dna/SKILL.md
```

Restart or reload the Agent if required.

## Use

Ask your Agent:

```text
Use peled-writing-dna to draft an abstract for my pure-blue PeLED study.
Read all five DNA guides first, then select five relevant exemplar papers.
Do not invent data; mark missing values as [DATA REQUIRED].
```

Select exemplars manually:

```bash
python peled-writing-dna/scripts/select_corpus.py \
  --skill-root peled-writing-dna \
  --article-type research-article \
  --tags blue-emission,stability-degradation \
  --count 5
```

Each result includes a DOI and `full_text_available`. If the flag is `false`, obtain the paper lawfully or ask the user to provide it. Never claim to have read a missing full text.

To add local papers, place files named `001.md` through `100.md` under `peled-writing-dna/references/raw/`, matching `source_file` in the corresponding metadata records.

Audit a draft:

```bash
python peled-writing-dna/scripts/audit_draft.py draft.md \
  --article-type research-article --json
```

Audit warnings are heuristics, not scientific-validity judgments.

## License and attribution

Distributed under **PolyForm Noncommercial License 1.0.0**. Noncommercial use, modification, and sharing are permitted with the required notices. Commercial use requires appropriate rights.

This package uses the workflow of [writing-dna-skill](https://github.com/larashero3-dotcom/writing-dna-skill), copyright (c) 2026 larashero3-dotcom. PeLED corpus analysis and skill implementation: copyright (c) 2026 jiahanwang0411. See `LICENSE` and `NOTICE`.

Do not upload paper full texts to this public repository unless you have explicit permission to redistribute them.
