---
name: peled-writing-dna
description: Draft, revise, and audit English perovskite light-emitting diode (PeLED) manuscripts using a Writing DNA distilled from 100 top-journal papers. Use for PeLED abstracts, introductions, results and discussion, conclusions, review outlines, figure/evidence planning, manuscript revision, or selection of relevant exemplar papers. Trigger on 钙钛矿发光二极管、PeLED论文写作、摘要、引言、结果讨论、顶刊风格、写作DNA及跨Agent迁移复用。
---

# PeLED Writing DNA

Apply a corpus-level, evidence-led writing system to PeLED research writing. Reproduce argumentation and presentation habits, not source facts. Use only Python's standard library. The public distribution includes 100 papers' metadata but no copyrighted full texts.

## 1. Complete the required startup before writing

1. Resolve the skill root as the directory containing this `SKILL.md`; do not rely on paths from the creating workspace.
2. Read all five files completely; none is optional:
   - `references/Writing-DNA.md` — integrated constraints and priorities.
   - `references/language-dna.md` — vocabulary, sentence rhythm, punctuation and claim calibration.
   - `references/structure-patterns.md` — abstract, introduction, results, review and perspective structures.
   - `references/cognitive-framework.md` — topic logic, evidence hierarchy and core propositions.
   - `references/visual-style-guide.md` — figure sequence, panels, captions, layout and color.
3. Identify the target section, article type (`research-article`, `review` or `perspective`) and topic tags from the request. Use existing tags in `references/corpus-metadata.csv` where possible.
4. Select five relevant exemplars:

```bash
python "<SKILL_ROOT>/scripts/select_corpus.py" --skill-root "<SKILL_ROOT>" --article-type "research-article" --tags "blue-emission,stability-degradation" --count 5
```

5. Check `full_text_available` for each result. Read available papers from `references/raw/` in full. If a paper is unavailable, obtain it lawfully using the returned DOI or ask the user to provide it before claiming to have read it. If retrieval reports a fallback, note the weaker topic match.

Do not draft from `Writing-DNA.md` alone or from memory of an earlier session. Never claim to have read missing full texts.

## 2. Preserve evidence integrity

- Give priority to the user's requested topic, journal, length, language and scientific facts.
- Never invent device metrics, mechanisms, experimental conditions, citations or literature benchmarks.
- Mark missing information explicitly as `[DATA REQUIRED]`, `[CITATION REQUIRED]` or `[VERIFY CONDITION]`; do not silently fill gaps.
- Do not copy factual claims from corpus papers into a new manuscript unless independently verified and cited.
- Distinguish observation, interpretation, simulation, extrapolation and speculation.
- Use `demonstrate/achieve/show` for direct device outcomes and `indicate/suggest` for mechanisms unless discriminating evidence establishes causality.
- Treat raw papers as private reference material; do not publish or redistribute them without permission.

## 3. Draft or revise by task

### A. Draft a manuscript section

1. Use `assets/manuscript-blueprint.md` to create a claim–evidence plan before prose.
2. Select the matching structure in `references/structure-patterns.md`:
   - performance-led research;
   - mechanism/stability-led research;
   - review;
   - question-driven perspective.
3. Apply the language and visual rules without forcing one journal's typography onto another.
4. Produce English manuscript prose by default. Use another language only when the user explicitly requests it.
5. Keep the design aligned with the introductory gap and connect every major claim to a control, metric or figure/panel.

### B. Revise an existing draft

1. Preserve all verified scientific facts unless the user requests substantive changes.
2. Diagnose before rewriting: gap alignment, evidence order, control logic, claim strength, sentence rhythm, figure callouts and conclusion boundary.
3. Revise toward the appropriate structure rather than merely replacing adjectives.
4. Report meaningful structural or evidentiary changes separately from language edits.
5. Flag missing evidence instead of repairing it with invented content.

### C. Plan figures or an evidence chain

1. Assign one claim-sized question to each main figure.
2. Use the research sequence: design/structure → bonding/energy → photophysics/degradation → device/statistics → stability/application.
3. Use the review sequence: taxonomy → benchmark → strategy comparison → challenges.
4. Specify panels, controls, conditions, units, sample colors, statistics and caption requirements.

### D. Audit a draft

Run the deterministic warning script, then apply scientific judgment:

```bash
python "<SKILL_ROOT>/scripts/audit_draft.py" "<DRAFT.md>" --article-type "research-article" --json
```

Treat warnings as prompts for review, not as proof of scientific validity. Inspect long sentences, promotional language, unbenchmarked superlatives, missing controls, reproducibility, stability boundaries and visual-evidence links.

## 4. Use compact section rules

- **Title:** name the intervention and target outcome; avoid empty “study of” phrasing.
- **Abstract:** context → gap → design → mechanism → metrics with conditions → bounded significance.
- **Introduction:** field → best prior approaches → unresolved trade-off → design, mechanism and headline results.
- **Results/discussion:** organize by investigative question, not by instrument. Use purpose → comparison → quantitative observation → interpretation.
- **Conclusion:** intervention → mechanism → multidimensional result → enabled application/design rule → remaining boundary; introduce no new result.
- **Methods:** use precise passive constructions, complete conditions and reproducible parameters.
- **Review:** synthesize taxonomies, contradictions and design rules instead of listing papers.
- **Figures/captions:** let prose interpret and captions define panels, samples, conditions, units and sources.

Consult `references/language-statistics.json` only when exact corpus statistics are needed. Consult `references/visual-reading-notes.md` for paper-specific visual evidence.

## 5. Apply the final quality gate

Before delivery, verify:

1. The design answers the introductory gap.
2. EQE is not isolated from relevant luminance, spectra, roll-off, lifetime, area, energy or reproducibility metrics.
3. Controls discriminate between explanations.
4. Material changes connect to device outcomes through evidence.
5. Champion, average, fitted, simulated and extrapolated values are distinguished.
6. Strong adjectives and causal verbs match the evidence.
7. Figures form a coherent main-text chain and use consistent sample naming/colors.
8. The conclusion answers the opening problem and states a boundary.
9. No missing fact or citation has been fabricated.
10. The output follows the user's explicit instructions before corpus conventions.
