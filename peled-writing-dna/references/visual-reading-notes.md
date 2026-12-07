# Visual Reading Notes

## Scope and method

All detected main-figure pages were rendered and inspected for eight representative papers: 001, 010, 040, 059, 070, 077, 094 and 100. Supplementary and Extended Data figures were excluded from the close visual comparison because the objective is the main-text evidence architecture. The sample covers Nature, Nature Electronics, Nature Sustainability, ACS Energy Letters, Advanced Functional Materials, Advanced Energy Materials and JACS, as well as publisher typeset and accepted-manuscript layouts.

Across the full corpus, caption detection found a mean of 6.44 and median of 6 main-caption lines per paper (approximate, range 2–16). Every paper had at least two detected captions. These counts are extraction estimates, not claims about the exact number of printed figures.

## Paper-by-paper observations

### 001 — Ultra-bright, efficient and stable PeLEDs

- Figure sequence: core/shell design and time-resolved TEM → XPS/UPS and energy levels → PL, TRPL and temperature maps → device architecture, EQE, luminance, histograms, CIE, device photograph and lifetime.
- Function: the figures form a complete causal chain from material formation to bonding, photophysics and device-level validation.
- Presentation: dense multi-panel figures above two-column prose; consistent comparison colors and extensive panel-level captions.
- Prose–image relationship: the text interprets individual panels rather than merely referring to a whole figure.

### 010 — PeLED review

- Figure sequence: literature EQE benchmark scatter → recombination and energy-landscape schematics → literature emission spectra, photographs and device curves → roll-off comparisons → lifetime comparisons.
- Function: figures synthesize the field, define mechanisms and enable cross-study comparison rather than presenting a new experiment.
- Presentation: mixed original explanatory graphics and reproduced literature panels; long captions include sources and permissions.
- Prose–image relationship: prose supplies taxonomy and interpretation while figures carry exact benchmark values and contrasting device behaviors.

### 040 — Degradation pathways in blue PeLEDs

- Figure sequence: device architecture and baseline lifetime → time-dependent EL and chlorine-drift model → field/electron/hole-only controls and XPS → degradation spectroscopy → final degradation schematic and improved lifetime.
- Function: each figure eliminates an alternative explanation or strengthens the chlorine-loss mechanism; the final figure closes the loop with a mitigation strategy.
- Presentation: accepted-manuscript layout, dense multi-panel scientific plots, false-color EL maps and schematic device stacks.
- Prose–image relationship: transitions such as “to further reveal” and “to evaluate” explicitly assign an investigative role to the next figure.

### 059 — Sustainable PeLEDs

- Figure sequence: cradle-to-grave system map → grouped life-cycle impact bars → toxicity-source radial plots → mitigation scenarios and model curves → radar comparisons and production-cost bars.
- Function: figures contain much of the study’s exact quantitative evidence; the prose interprets trade-offs and identifies effective mitigation levers.
- Presentation: soft green, blue, yellow and pink category backgrounds; many panels and grouped bars; two-column Nature Sustainability layout.
- Prose–image relationship: figure-first quantitative reasoning, followed by implications for commercially sustainable design.

### 070 — Blue PeLED strategies review

- Figure sequence: device/work-principle diagrams → NC composition and ligand strategies → quasi-2D energy funneling → mixed-halide and interface strategies → lifetime testing modes → conclusion and outlook.
- Function: figures classify strategies and compress results from many studies; they do not follow a single experiment.
- Presentation: numerous reproduced multi-panel spectra, schematics and device curves; captions are long and include copyright/permission statements.
- Prose–image relationship: the section heading supplies the taxonomy, and each figure acts as visual evidence for that category.

### 077 — Perovskite–organic blend LEDs with SAM interlayers

- Figure sequence: quasi-2D/additive design, AFM and GIWAXS → baseline device characteristics → SAM device stack and energy alignment → transient absorption and energy funneling → operational stability.
- Function: combines morphology, device physics and spectroscopy to explain improved injection, recombination and stability.
- Presentation: accepted-manuscript layout with figures embedded near the corresponding discussion; magenta/cyan comparisons distinguish conditions.
- Prose–image relationship: the text alternates between performance interpretation and mechanistic investigation, with figures marking those turns.

### 094 — Perovskite QDs in a perovskite matrix

- Figure sequence: crystallization and energy-landscape model → GIWAXS/TEM structural evidence → transient absorption and optical kinetics → electroluminescence and operating stability.
- Function: establishes epitaxial/matrix formation before explaining carrier dynamics and device benefits.
- Presentation: two-column JACS layout, dense multi-panel figures and detailed captions.
- Prose–image relationship: structural evidence precedes photophysics; device validation comes only after the material mechanism is established.

### 100 — Suppressing Auger recombination for pure-blue PeLEDs

- Figure sequence: ligand-exchange design and STEM → transient absorption maps/kinetics → excitation- and temperature-dependent PL plus DFT charge density → device curves, CIE and device statistics → mechanism schematic and spectral/operational stability.
- Function: connects ligand chemistry to Auger suppression and then to lower roll-off and improved device performance.
- Presentation: accepted-manuscript single-column layout; false-color maps, microscopy, energy diagrams and box plots; captions sit directly below figures.
- Prose–image relationship: the text uses “to further verify” and “to understand” to introduce each additional evidence layer; the box plot carries reproducibility evidence beyond the champion device.

## Cross-sample rules

1. **Figures are argumentative units.** A main figure normally answers one design, mechanism, comparison or validation question.
2. **Multi-panel construction is the default.** Panels move between schematic, structural, spectroscopic and device evidence rather than repeating the same measurement without purpose.
3. **Controls are visually persistent.** Control and modified samples retain contrasting colors across related panels, making the comparison itself part of the argument.
4. **False color is informational.** Blue–green–red heat maps encode time, wavelength, intensity, phase or spatial variation; they are not decorative gradients.
5. **Photographs are evidentiary.** Device emission photographs, solution color and flexible/large-area demonstrations support color, uniformity or integration claims.
6. **Captions do substantial work.** They define panels, conditions, units, sample names and reproduced-source permissions. Main prose interprets; captions make the figure auditable.
7. **Research and review figures differ.** Research figures usually progress from design to mechanism to device validation. Review figures usually progress from taxonomy to benchmark comparisons and challenges.
8. **Publisher design must be separated from author style.** Nature/ACS/Wiley typeset PDFs usually use two columns and publisher-specific headers. Accepted manuscripts may be single column with figures embedded near discussion. These are venue/version effects, not a single authorial typography DNA.
9. **No universal palette exists.** Publisher schematics often use restrained pastel colors, while plots use high-contrast sample colors and blue–green–red heat maps. Exact colors should follow meaning and venue rather than a fixed brand palette.
10. **Markdown-only signals are incomplete.** MarkItDown removes most font, color and bolding information. Exact font sizes, digital bold density and colored-text rules therefore cannot be inferred reliably from this corpus; the guide records PDF-observed rules instead.
