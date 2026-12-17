# Logic Architecture & Intro-to-Body Consistency Guide

This reference governs **macro logic**, **structural coherence**, and **section-level narrative pacing**. Treat Tier 1 checks as mandatory and Tier 2 blueprints as flexible defaults adapted to the paper's actual research direction.

---

## 1. Mandatory Pre-Polish Audit: Intro-to-Body Logic Matrix (Tier 1)

Before rewriting a single sentence of the Abstract or Introduction, scan the entire manuscript (Sections II–V/VI) and verify four alignment axes:

### 1.1 Head-to-Tail Coverage Audit
Build a quick mapping table internally:

| Core Factor / Problem Mentioned in Sec. I | Actually Modeled in Sec. II–III? | Actually Verified in Simulation/Experiment? | Action |
|---|---|---|---|
| Factor A | Yes | Yes | Keep and highlight clearly in the causal chain |
| Factor B | Mentioned only as minor guard / side branch | Not demonstrated | Demote from Abstract/Contributions; keep only in Sec. II modeling (flag for author) |
| Factor C | No (pure filler background) | No | Trim filler text so opening stays tightly aligned with the real paper |
| Factor D (missing in Intro) | Yes (core modeling element) | Yes | Bring into Section I's narrative chain using only facts from Sec. II–IV |

**Rule**: Never invent modeling or simulation justifications to rescue a mismatch. Flag mismatches in the revision memo with concrete options (e.g., trim from Intro vs. keep and let author add evidence).

### 1.2 Causal Chain, "Fact → Consequence (So-What)", & Inter-Paragraph Cohesion Audit
A strong control/networked-systems introduction is **not** a collection of independent mini-surveys or bare factual announcements. Extract the paper's real closed-loop causal chain—for example:
- *Application need → networked architecture → limited bandwidth / sparse scheduling → cyber threats or channel imperfections → physical/estimation constraint → failure mode of existing schemes → unified design objective.*

Run three checks on every paragraph in Section I:
- **The "So-What" (Fact → Consequence) Check (Strictly Source-Grounded)**: Never stop after merely reporting a list of papers if the source text already provides a natural consequence or limitation. Close paragraphs by surfacing **only consequences and limitations genuinely supported by the source manuscript**—**never** fabricate new mid-paragraph critiques or unstated technical jargon (e.g., inventing extra limitations for cited works that the author did not discuss), and never delete a cited method's core objective (e.g., *to maintain stability*) when tightening prose.
- **Paragraph-Boundary Interlock**: Verify that the **consequence/limitation at the end of Paragraph $k$** directly motivates the **opening sentence of Paragraph $k+1$** (e.g., Paragraph $k$ closes by noting that detection-only methods cannot recover corrupted feedback without incurring degradation → Paragraph $k+1$ opens directly with recovery-oriented methods).
- **Genuine Causality Only**: Ensure connectors (`However`, `Although`, `Beyond`, `Therefore`, `Thus`) reflect real logical contrast or deduction; delete every unsupported `Therefore` / `Thus` and hollow wrap-up ("Protecting X is therefore important").

### 1.3 Literature Review Purposefulness & Self-Attribution Guard
- **No "Shopping-List" Citations**: Group cited papers by technical mechanism and shared limitation, not isolated sentence-by-sentence summaries. Avoid reusing the exact same citation cluster redundantly across adjacent paragraphs unless serving a clearly distinct point.
- **No Self-Attribution Errors (Mandatory Cross-Check)**: Compare the paper's own proposed mechanism keywords (from Abstract / Section II–III titles) against every literature-review sentence. Never allow a survey sentence to attribute the paper's own novel mechanism to a cited reference.
- **Concrete Gaps, Not Vague Hand-Waving**: Avoid empty claims like "X has rarely been studied" when papers actually exist; specify *what* existing studies restrict or overlook and *what failure mode or trade-off that oversight causes*.

### 1.4 Lead-In / Outcome-Driven Contributions / Body Closure Audit
- **Lead-In Paragraph**: Keep the transition paragraph before the contribution list short (typically **2–3 high-level sentences** stating problem scope and overarching framework). Never list detailed sub-variables, secondary modeling blocks, or repeat the contribution bullets inside the lead-in.
- **Outcome-Driven (Non-Procedural) Contributions**: Typically **2–3 cohesive, non-overlapping items** adapted to the paper's actual substance. Never write a contribution bullet as a step-by-step `if / else if / else` execution flowchart—instead, structure each bullet as **"[Core mechanism/theoretical result] is designed/established → [what limitation it overcomes or concrete closed-loop/analytical benefit it achieves]"**, leaving algorithmic steps to Section II/III. Keep distinct responsibilities cleanly separated across bullets (e.g., Mechanism Design + Effect vs. Unified Modeling + Theory + Validation, without mixing modeling boilerplate into the mechanism bullet).
- **Zero Unsubstantiated Claims**: Every mechanism highlighted in the contribution bullets must appear visibly in both analysis and validation.

---

## 2. Abstract Blueprint (Tier 2 Default)

Aim for a crisp, high-level **4–6 sentence** narrative (roughly **120–160 English words** or **200–280 Chinese characters**) that conveys problem, gap, method, theoretical guarantee, and validation **without** walking line-by-line through flowcharts, internal tuning constants, secondary modeling sub-details, or hardware specs:

1. **Scope (1 sentence, punchy ~18–25 words)**: State what control/estimation/defense problem is addressed, for what system class, and under which primary conditions or threats. Avoid cramming every secondary constraint into Sentence 1 if it will be stated in Sentence 4 (**zero constraint repetition across Abstract sentences**).
2. **Softened Gap / Motivation (1 sentence)**: State what existing approaches overlook or struggle with **and what concrete consequence follows**, using measured language (`However, ... is often overlooked in existing ..., which may lead to ...`).
3. **Core Mechanism & High-Level Effect (1 sentence)**: Introduce the proposed scheme and state *what it achieves at the conceptual level*—keep secondary modeling blocks (e.g., standard hold/feedthrough mechanics) and step-by-step decision branches out of this sentence unless they are the central contribution.
4. **Modeling & Analytical Guarantees (1 sentence)**: State the key theoretical criteria established (e.g., stability, disturbance attenuation, convergence, consensus, or controller–trigger co-design) under the full set of operating conditions. Avoid stuffing the abstract with routine proof machinery labels unless the proof technique itself is the novelty.
5. **Validation (1 sentence, crisp)**: Briefly state the validation type (comparative simulations, numerical examples, hardware/PIL/HIL tests) and overall takeaway (`to verify the feasibility/effectiveness/superiority of the proposed strategy`). **Do not crowd the abstract with lists of specific simulation percentages, repetitive metric lists, or MCU specs** (unless the target venue explicitly requires quantitative metrics in the abstract).
6. **Abstract Acronym Discipline**: Standard headline system, method, and threat acronyms (e.g., NCS, DoS, FDI, PIL) are normal in IEEE Abstracts even if appearing once; however, keep secondary/implementation acronyms (e.g., auxiliary hold blocks, hardware registers, or sub-module abbreviations) out of the Abstract.

---

## 3. Introduction Funnel Blueprint (Tier 2 Default — Adapt Paragraph Count to Subfield)

Use a progressive **funnel structure** where each paragraph narrows the focus toward the exact research gap:

1. **Opening Paragraph — Domain Value & Transition to Core Context**
   - Start naturally with research context and domain relevance rather than an abrupt blunt comparison (`X outperforms Y`). Vary openings naturally across manuscripts (e.g., `In recent years, ... have attracted growing attention...`, `Over the past decade, ... have played an increasingly vital role in ...`, `With the rapid expansion of ..., ... have been widely deployed in ...`, or `Driven by the growing demand for ..., ... have received considerable attention...`) instead of reusing one rigid stock sentence for every paper.
   - Briefly state why the networked/distributed/estimated architecture matters, then pivot cleanly (`However, ...`) to the core challenges introduced by the communication channel, environment, or physical plant.
2. **Middle Paragraphs (Typically 2–4 paragraphs, one per real technical dimension of the paper)**
   - **Dimension 1** (e.g., communication scheduling / event-triggered transmission / estimation loop): Core bottleneck → conventional limitation → main paradigm → compact taxonomy of advanced variants.
   - **Dimension 2** (e.g., cyberattacks / stealthy deception / DoS–FDI / packet dropouts): Link directly from Dimension 1 (`Although ... can save communication resources, ... remain vulnerable to ...`) → introduce threat classes and mechanisms → introduce practical adversarial constraints (e.g., finite energy, stealthiness, unknown parameters) → identify gap in existing defenses.
   - **Dimension 3** (if applicable, e.g., physical constraints such as actuator saturation, quantization, or structural nonlinearities): Link directly from Dimension 2 (`Beyond network-side threats, ...`) → explain mechanism/constraint → pinpoint the exact remaining bottleneck that motivates the proposed scheme.
   - *Flexibility Note*: Match the number and order of middle paragraphs to the paper's actual technical pillars. Never invent a paragraph for a constraint the paper does not study, and never merge two genuinely distinct pillars into a 25-line wall of text.
3. **Motivation Bridge + Contributions**
   - Short 2–3 sentence bridge (`Motivated by the above discussion, this paper investigates ...`).
   - Numbered contribution list (`1)`, `2)`, [`3)`]), each starting with the concrete innovation and immediately stating its technical benefit or analytical guarantee.
4. **Organization & Notation**
   - **Organization**: One compact paragraph (3–4 lines), concise and parallel across sections.
   - **Notation**: Compact inline paragraph covering only special symbols actually used in the paper (can sit at the end of Section I or the opening of Section II—follow the manuscript's existing convention unless inconsistent).

---

## 4. Paper-Wide Structural Flow Checklist

- **Information Disclosure Pacing**: Introduce abstract symbolic models in Section II; defer concrete numerical plant/simulation parameter values to the Simulation/Experiment setup section (avoid putting a large numerical parameter table prematurely in Problem Formulation).
- **Title Discipline & Preservation**: Aim for a balanced **2-line** IEEE journal title that clearly names the method, target system/problem, and core challenge, avoiding undefined abbreviations unless requested. By default, **preserve the author's original title verbatim** unless it contains a clear grammatical error or severe layout overflow; present optional more idiomatic title suggestions in the revision memo rather than modifying the title unilaterally.
- **No Forward Spoilers in Remarks**: Remarks in Section II should clarify modeling significance or contrast with existing literature—never spoil later section numbers ("which lays the foundation for Section III-B") or compare against the author's discarded internal drafts.
- **No Single-Point Over-Fragmentation**: Avoid creating a tiny, defensive standalone subsection (e.g., a 1-paragraph parameter-tuning excuse) when a single clear sentence in the simulation setup suffices.
