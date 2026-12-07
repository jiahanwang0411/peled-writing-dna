# Structure Patterns

> L2 structural analysis of all 100 papers, with close-reading evidence from 24 representative articles. Per-article classifications are available in `corpus-metadata.csv`; full representative-reading annotations are not included in this public distribution.

## 1. Universal Research-Article Spine

Most research papers follow a **problem-driven evidence chain**, not a chronological laboratory log:

```text
Application or scientific importance
→ Specific bottleneck or unresolved trade-off
→ Material/device design intended to remove that bottleneck
→ Structural and compositional confirmation
→ Photophysical, interfacial or degradation mechanism
→ Device-level performance and reproducibility
→ Operational/application validation
→ Significance and remaining boundary
```

The design must answer the same problem introduced at the beginning. Do not introduce an unrelated performance metric at the end.

## 2. Content Type A — Performance-Led Research Article

**Use when:** the main contribution is a new emitter, interface, architecture or process that improves EQE, luminance, color purity, energy efficiency or scalable fabrication.

### Abstract: six-move sequence

1. **Context (1–2 sentences):** why the emitter/device matters for display, lighting, communication or another application.
2. **Gap (1–2 sentences):** the precise property that prevents simultaneous performance, such as charge confinement versus transport.
3. **Design (1 sentence):** “Here, we report …”, naming the actual intervention rather than only the outcome.
4. **Mechanism (1–3 sentences):** how structure, bonding, energy alignment or dynamics produce the improvement.
5. **Quantitative validation (1–2 sentences):** EQE plus the relevant companion metrics, test conditions and, where available, averages/statistics.
6. **Significance (1 sentence):** a bounded implication for design or application.

### Introduction: four functional paragraphs

```text
P1 Field and application value; define the relevant device/material family.
P2 Best existing approaches and what they have achieved, with literature benchmarks.
P3 The unresolved trade-off or failure mechanism; explain why current approaches cannot simply be combined.
P4 “Here, we …”: design, structural consequence, mechanism and headline results in the same order as the main figures.
```

### Main body and figure roles

```text
Fig. 1 Design concept, synthesis/fabrication and structural proof.
Fig. 2 Composition, bonding, morphology or energy-level validation.
Fig. 3 Photophysics, charge dynamics or optical behavior.
Fig. 4 Device architecture, J–V–L, EQE, spectra, CIE and statistics.
Fig. 5 Operational stability, reproducibility or application demonstration.
```

Allow the order to change when device performance must be shown early. The invariant is that **every major claim receives a corresponding evidence block**.

### Closing

Use a compact summary that restates the intervention, mechanism and multidimensional result. End with the design route or application enabled, not with an unrelated grand claim.

## 3. Content Type B — Mechanism-, Stability- or Degradation-Led Research Article

**Use when:** the central contribution is explaining ion migration, halide segregation, Auger recombination, electron–phonon coupling, interfacial degradation, spectral drift or operational failure.

### Opening

Start with the observed failure and why its origin remains unresolved. Distinguish the alternative explanations:

```text
Observed instability/failure
→ Candidate causes A, B and C
→ Missing discriminating evidence
→ Experimental strategy designed to separate A, B and C
```

### Evidence ladder

1. **Baseline:** establish device performance and the failure signature.
2. **Temporal/operando evidence:** track EL, PL, voltage, composition or structure during operation.
3. **Controls:** change only the layer, carrier pathway, atmosphere, bias or thermal condition needed to test the hypothesis.
4. **Compositional/structural evidence:** use XPS, ToF-SIMS, microscopy, diffraction or mapping to identify the active species/process.
5. **Photophysical evidence:** connect the degradation pathway to recombination, carrier dynamics or energy transfer.
6. **Model and boundary:** state what the evidence supports and what remains uncertain.
7. **Intervention:** suppress the identified pathway and validate improved stability or spectral fidelity.

### Transition language

Use investigative pivots such as:

- “To distinguish these possibilities, …”
- “To further verify this assignment, …”
- “To isolate the effect of [carbon/carrier/interface], …”
- “Having established [observation], we next examined [cause].”

The final mechanism schematic should summarize an argument already proven, not substitute for missing evidence.

## 4. Content Type C — Review or Perspective-Style Review

**Use when:** the contribution is taxonomy, comparison, conceptual organization and a research agenda.

### Review architecture

```text
Field progress and practical motivation
→ Scope and organizing questions
→ Device/working principles and metrics
→ Taxonomy by material, emission color, mechanism or engineering strategy
→ Cross-study benchmark comparison
→ Contradictions, measurement limitations and unresolved mechanisms
→ Prioritized challenges and actionable outlook
```

### Section-level pattern

```text
Define the category
→ Explain the physical basis
→ Compare representative studies
→ Identify why results differ
→ State which strategy is promising and under what conditions
```

A review is not a sequence of “X et al. reported…” summaries. Each subsection must end with synthesis, comparison or a design rule.

### Visual structure

Use benchmark plots, timelines, mechanism diagrams and comparison tables. Reproduced literature figures require precise source/permission captions. The final outlook should name specific measurement standards, material constraints and application conditions rather than generic “more research is needed”.

## 5. Content Type D — Question-Driven Perspective

Only one corpus article uses this form, so treat it as a supplementary pattern rather than a dominant rule.

```text
Direct question or apparent contradiction
→ Why existing metrics cannot answer it
→ Minimal theoretical model and assumptions
→ Comparison with published device data
→ Conditions under which the answer is yes/no
→ Design guidelines and limitations
```

Keep assumptions explicit. Distinguish theoretical prediction from demonstrated device performance.

## 6. Venue and Version Variations

- **Nature-style continuous main text:** short thematic subheadings, dense abstract, early design/mechanism statement, Methods later. Do not force “Introduction/Results/Discussion” headings if the venue does not use them.
- **ACS/Wiley research format:** Abstract → Introduction → Results and Discussion → Conclusion/Summary → Experimental Section/Methods.
- **Review format:** numbered thematic sections and subsections are acceptable and useful.
- **Accepted manuscript/preprint:** preserve the scientific structure even when the layout is single column; do not infer argument structure from publisher typography.

## 7. Transition and Paragraph Blueprints

### Design to characterization

“To confirm that the designed structure was formed, [technique] was used to examine [property].”

### Characterization to mechanism

“Having established [structural fact], we next investigated its effect on [carrier/process].”

### Mechanism to device

“To determine whether this mechanism translates into device benefits, [architecture/devices] were fabricated.”

### Performance to stability

“Since high initial performance does not guarantee operational stability, [lifetime/spectral/thermal tests] were further conducted.”

### Evidence to boundary

“Although these results support [mechanism], [alternative explanation/limited condition] cannot yet be excluded.”

## 8. Structural Failure Modes

1. A gap stated in the introduction that the experiment never answers.
2. An abstract that lists metrics without explaining the design or mechanism.
3. Results arranged by instrument rather than by research question.
4. A mechanism introduced only in the conclusion without a preceding evidence ladder.
5. Device performance shown without a control or reproducibility evidence.
6. A review that catalogs papers but supplies no taxonomy, comparison or design rule.
7. An outlook that ignores the limitations already identified in the article.
