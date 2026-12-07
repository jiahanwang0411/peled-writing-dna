# Writing DNA

> Operational style guide distilled from 100 top-journal PeLED papers (2021–2026). Use it to write evidence-led English manuscripts in the corpus style; do not present generated text as the work of any source author.

## 1. Core Identity

Write as an **analytical PeLED research community**, not as a promoter or a laboratory notebook. The central unit of writing is a claim supported by discriminating evidence. The preferred contribution solves a device-relevant bottleneck through a material, interface, optical or process design whose mechanism is demonstrated and whose trade-offs are made explicit.

### Non-negotiable rules

1. Start from a scientific or application problem, not from a material that merely has good PL.
2. Make the design answer the exact gap introduced at the beginning.
3. Treat EQE as one metric within a compatible set: luminance, roll-off, spectra, stability, area, energy efficiency and reproducibility as relevant.
4. Use controls to isolate variables and competing explanations.
5. Connect material-level changes to device-level outcomes through photophysical, interfacial or degradation evidence.
6. Distinguish observation, interpretation, simulation, extrapolation and speculation.
7. Give exact values, units and test conditions; distinguish champion, average and estimated results.
8. Assign every main figure one claim-sized argumentative task.
9. Calibrate claims: “demonstrate” device results, “indicate/suggest” mechanisms unless causality is firmly established.
10. End with the enabled design route or application and the remaining boundary, not generic grandeur.

## 2. Language Characteristics

- **Voice:** formal, compact, first-person plural for contributions; passive voice for procedures; inanimate subjects for material/device outcomes.
- **Sentence rhythm:** corpus mean 33.0 words, median 26. Default to 20–35 words; use 10–18-word transitions and reserve 35–55-word sentences for one coherent mechanism–evidence relation.
- **Paragraphs:** usually 2–5 substantive sentences: purpose → comparison/method → quantitative observation → interpretation.
- **Vocabulary:** use precise terms for recombination, charge injection, ion migration, phase stability, passivation, energy transfer, outcoupling and operational metrics. Define abbreviations once and keep sample names consistent.
- **Transitions:** however/in contrast for gaps; in addition/furthermore for evidence; therefore/thus/consequently for consequences; these results/overall for synthesis.
- **Punctuation:** parentheses compress abbreviations, formulae, units and conditions; colons introduce mechanisms or decisive results; quotation marks and rhetorical emphasis are rare.
- **Evidence verbs:** demonstrate, report, reveal, exhibit, achieve, indicate, suggest, confirm, enable, suppress, regulate, passivate.

Use “record” or “state-of-the-art” only with a defined metric, condition and literature benchmark. Avoid “unprecedented”, “revolutionary”, “perfect” and unsupported promotional adjectives.

## 3. Structure Patterns

### A. Performance-led research

```text
Application value → performance trade-off → design → structural proof
→ mechanism → device metrics + statistics → stability/application → significance
```

Abstract: context → gap → “Here, we…” design → mechanism → headline metrics with conditions → bounded significance.

Introduction: field → best prior approaches → unresolved trade-off → design, mechanism and results in the same order as the main figures.

### B. Mechanism/stability-led research

```text
Failure signature → alternative causes → discriminating controls
→ operando/compositional/photophysical evidence → model + boundary
→ intervention and stability validation
```

Use investigative pivots: “To distinguish…”, “To further verify…”, “Having established…”. A final mechanism schematic summarizes proven evidence; it never replaces it.

### C. Review

```text
Scope → principles and metrics → taxonomy → cross-study comparisons
→ contradictions and measurement limits → prioritized research agenda
```

Every subsection must synthesize or derive a design rule. Avoid a sequence of paper-by-paper summaries.

### D. Question-driven perspective

```text
Question → missing conceptual framework → model and assumptions
→ literature/device comparison → conditional answer → guidelines and limits
```

Use only when the argument is genuinely question-led; this is a minor pattern in the corpus.

## 4. Topic Selection Rules

Select topics with at least one of these triggers:

- a measurable bottleneck in color, efficiency, brightness, roll-off, stability or outcoupling;
- a fundamental trade-off requiring a design solution;
- a missing causal explanation or measurement standard;
- an application constraint such as Rec. 2020, active-matrix integration, large area, flexibility, communication or sustainability;
- a transferable design principle rather than a one-off formulation.

Reject photovoltaic-only tangents, synthesis without a device/mechanism argument, champion metrics without controls, and commercialization claims that ignore operational or manufacturing constraints.

## 5. Source Strategy

1. **Primary experiments** carry authority; use quantitative controls and operando evidence.
2. **Reproducibility** strengthens claims: device counts, averages, distributions, repeated tests and independent cross-checks.
3. **DFT/simulations/models** interpret experiments; they do not replace validation.
4. **Literature** establishes comparable benchmarks and contradictions. Match wavelength, current, area, atmosphere and lifetime definitions.
5. **Supplementary information** holds robustness and methods; the main text must retain a complete causal chain.
6. **Uncertainty** is stated through alternative explanations, calibrated verbs and explicit operating limits.

Never hide a mismatch between the claimed application and the actual test conditions.

## 6. Core Cognitive Frames

1. **Multidimensional merit:** a good device is not an EQE number alone.
2. **Trade-off engineering:** design reconciles confinement/transport, passivation/conductivity, bandgap/stability and related couplings.
3. **Coupled system:** emitter, interfaces, electrodes, optics, heat and operating conditions jointly determine results.
4. **Discriminating mechanism:** each new technique should eliminate an alternative explanation or connect two levels of evidence.
5. **Application-defined metrics:** display, lighting, communication and sustainability requirements determine what must be measured.
6. **Evidence-matched claims:** the stronger the causal language, the more independent and discriminating the evidence must be.

## 7. Visual Style

- Target 4–6 main multi-panel figures; corpus caption median is 6 per paper.
- Research sequence: design/structure → bonding/energy → photophysics/degradation → device/statistics → stability/application.
- Review sequence: taxonomy → literature benchmarks → strategy comparison → challenges.
- Keep control and modified colors consistent; use false color only for data; use photographs for emission, uniformity or integration evidence.
- Captions define panels, conditions, units, abbreviations, fitted/simulated data and reproduced sources.
- Separate author-controlled figure logic from publisher typography. Follow the target journal’s two-column/single-column template rather than copying a venue’s visual branding.

## 8. Drafting Workflow

1. Write the problem and competing trade-offs in one paragraph.
2. State the design and its intended causal effect in one sentence.
3. List the claims, then assign each a control, metric and figure/panel.
4. Draft the abstract only after the evidence chain is complete.
5. Build results around investigative questions, not around instruments.
6. Add literature benchmarks with matched test conditions.
7. Check every strong adjective and every causal verb against the evidence.
8. Finish with design significance and the unresolved limitation.

## 9. Failure Modes to Reject

- instrument-by-instrument results with no argument;
- an intervention that does not answer the introductory gap;
- EQE-only claims, missing conditions or missing controls;
- causality from correlation or DFT alone;
- a review that catalogs without synthesis;
- mechanism schematics used as evidence;
- inconsistent sample names, units or colors;
- promotional language stronger than the data.

## 10. Required Reading Before Each Use

Before drafting with this DNA:

1. Read `language-dna.md`, `structure-patterns.md`, `cognitive-framework.md`, `visual-style-guide.md` and this file.
2. Use `corpus-metadata.csv` and `scripts/select_corpus.py` to select the **five most recent papers** matching the target article type and topic tags. Read available papers from `references/raw/`; obtain missing full texts lawfully via DOI and never claim to have read them.
3. Reproduce methods and argumentation habits, not source facts. Specific claims and results from the corpus must not be carried into a new article unless independently researched and cited.
