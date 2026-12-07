# Visual Style Guide

> L6 analysis of caption patterns across all 100 papers and every detected main figure in papers 001, 010, 040, 059, 070, 077, 094 and 100. Detailed observations are in `visual-reading-notes.md`; page-rendered images are not included in this public distribution.

## 1. Image Strategy

### Density and placement

Caption detection gives a mean of 6.44 and median of 6 main-caption lines per paper (approximate range 2–16). A practical research-paper target is **4–6 main figures**, each containing multiple panels with a distinct evidentiary role.

- Place a figure near the prose that interprets it.
- Use the first main figure to establish the design or organizing framework, not an arbitrary attractive image.
- Use the final main figure for operational stability, mechanism closure, application validation or a synthesis model.
- Do not spend main-figure space on routine optimization that belongs in Supplementary Information.

### Figure functions

| Function | Typical content | Argumentative role |
| --- | --- | --- |
| Design/explanatory | Material structure, synthesis route, device stack, energy diagram, lifecycle map | Defines the intervention or conceptual model |
| Structural evidence | TEM/STEM/SEM/AFM, XRD/GIWAXS, mapping, XPS/UPS | Confirms that the designed structure/composition exists |
| Photophysical evidence | PL/PLQY/TRPL/TA, temperature maps, carrier dynamics | Connects structure to recombination and energy transfer |
| Device evidence | J–V–L, EQE, ECE, EL spectra, CIE, current efficiency | Validates device-level benefit and metric compatibility |
| Stability evidence | Lifetime, spectral drift, operando composition, thermal/bias tests | Tests operational relevance and degradation pathways |
| Benchmark evidence | Literature scatter, timelines, comparison bars, radar plots | Positions a result within the field or review taxonomy |
| Application evidence | Device photographs, large-area pixels, flexible/wearable displays | Supports color, uniformity, integration or demonstration claims |

### Research-article sequence

```text
Design + structure
→ Bonding/morphology/energy levels
→ Photophysics or degradation mechanism
→ Device performance + statistics
→ Stability/application or mechanism closure
```

### Review sequence

```text
Working principle/taxonomy
→ Historical or literature benchmark
→ Strategy-specific examples
→ Contradictions and measurement comparisons
→ Challenges and research agenda
```

## 2. Multi-Panel Construction

Multi-panel figures are the default. A panel should have a unique job, and the set should answer one claim-sized question.

### Good panel logic

- **a:** design or schematic; **b–e:** structural evolution; **f–i:** quantitative confirmation.
- **a,b:** control and modified samples; **c,d:** kinetic comparison; **e,f:** model or energy diagram.
- **a:** device stack; **b,c:** spectra and color; **d,e:** performance; **f:** statistics or lifetime.

Keep control and modified sample colors consistent within and across figures. Avoid redundant panels that merely repeat the same conclusion with no new condition or scale.

## 3. Prose–Figure Collaboration

1. Introduce the investigative purpose before the figure: “To verify…”, “To distinguish…”, “To evaluate…”.
2. Refer to the exact panel when only one panel supports the claim.
3. The main prose interprets trends and consequences; the caption records panel labels, conditions, sample names, units and sources.
4. Do not repeat every numerical value visible in the figure. Extract the comparison that advances the argument.
5. Use a final schematic only after the underlying mechanism has been established.

## 4. Captions

Captions are audit devices, not afterthoughts.

- Start with the figure’s claim or subject: “Surface passivation…”, “Operating characteristics…”, “Degradation mechanisms…”.
- Define every panel and important abbreviation.
- Include stress conditions, initial luminance, current density, wavelength, temperature and sample identifiers when relevant.
- Distinguish measured, fitted, simulated and extrapolated data.
- For reproduced review figures, include source and permission information.
- Ensure that the caption can make the figure intelligible without forcing the reader to search the full methods section.

## 5. Layout and Typography

### Publisher-typeset PDFs

Nature/ACS/Wiley samples commonly use two-column prose, figures spanning one or two columns, running headers and compact captions. Body text is generally serif; figure labels and publisher schematics commonly use sans-serif. Exact sizes are venue-controlled and should not be inferred as a universal author preference.

### Accepted manuscripts and preprints

Single-column layouts are common, with figures embedded near the discussion or collected later. Preserve the same scientific figure sequence, but allow more vertical whitespace and larger figures.

### Markdown limitations

MarkItDown removes most font, bolding and color data. Therefore this guide does **not** invent rules for digital bold density, exact point sizes or colored-text frequency. For a new manuscript, follow the target journal template and use the figure logic documented here.

## 6. Color and Emphasis

- **False color is data-bearing:** blue–green–red heat maps represent wavelength, time, intensity, phase or spatial changes.
- **High-contrast sample colors:** distinguish control, modified and alternative conditions consistently.
- **Pastel schematic colors:** separate layers, categories and lifecycle stages without overwhelming data curves.
- **Photographs:** use for emission color, pixel uniformity, mechanical flexibility or application demonstration, not for decoration.
- **No universal palette:** preserve accessibility and meaning before matching any publisher’s color scheme. Do not rely on red/green distinction alone.

## 7. Practical Figure Plan for a New PeLED Paper

| Figure | Question it must answer | Minimum content |
| --- | --- | --- |
| Fig. 1 | What is the design and was it realized? | Design schematic + structural/morphological proof |
| Fig. 2 | What changed chemically or electronically? | Bonding, energy levels, phase/composition or interface evidence |
| Fig. 3 | Which mechanism explains the change? | PL/TRPL/TA/operando data + controls + model boundary |
| Fig. 4 | Does it improve the complete device? | J–V–L, EQE/ECE, EL/CIE, control and statistics |
| Fig. 5 | Does it survive operation or enable application? | Lifetime, spectral stability, stress test or integration demo |
| Review figures | What taxonomy or field-level rule emerges? | Benchmark plots, timelines, comparison tables and source captions |

## 8. Visual Failure Modes

1. Attractive schematics that carry no claim or conceal missing evidence.
2. Many panels with no clear sequence or control mapping.
3. A mechanism diagram introduced before the data justify it.
4. Champion-device curves without distributions or repeated-device evidence.
5. Unlabeled conditions, inconsistent sample colors or missing units.
6. Treating supplementary figures as a substitute for a coherent main-text evidence chain.
7. Confusing publisher typography with the author’s scientific visual style.
