---
name: paper-polishing
description: >-
  Logic restructuring, bilingual (Chinese/English) academic polishing, and
  annotation-driven iterative revision for control theory, networked control
  systems (NCS), multi-agent systems (MAS), cyber-physical systems (CPS), and
  related engineering-theory papers. Use when the user wants to diagnose and
  restructure a paper's abstract/introduction logic, polish a full manuscript
  in Chinese or English without adding any new research content, bridge a
  Chinese-logic draft into idiomatic IEEE-style English, or process PDF/Word
  review annotations across revision rounds.
---

# Paper Polishing Skill

A disciplined workflow for logic restructuring, bilingual academic polishing, and multi-round annotation revision of control-theory, networked-system, estimation, and related engineering-theory manuscripts (compatible with LaTeX `.tex`, Word `.docx`, OCR/Markdown `.md`, and plain text).

---

## Core Principle: Three-Tier Governance

Rules in this skill are strictly stratified so that polishing strengthens logic and clarity **without** forcing incompatible templates onto different research subfields:

1. **Tier 1 — Hard Invariants (Never Violate)**
   - **Zero Substantive Additions**: Never invent new research claims, physical mechanisms, mathematical assumptions, theorem conditions, lemmas, citations, baselines, or quantitative results. Polish structure, logic flow, and expression using **only** content already grounded in the source manuscript.
   - **Logic Explicitization vs. Fabrication (Crucial Boundary)**: Surfacing a consequence, limitation, or design benefit that is *already implied by the manuscript's own setup or demonstrated later in its analysis/ablation* is **required logic explicitization**, not fabrication. Inventing unstated physical causes, new assumptions, new comparisons, or unverified claims is **strictly forbidden**.
   - **Flag, Do Not Fabricate**: When the source paper has a real logical gap (e.g., an introduction claim not backed by simulation, a mismatch between theorem assumptions and simulation settings, or an OCR garble in an equation), report it explicitly in the revision memo for the author to decide—never fabricate technical text to patch it.
   - **Intro-to-Body Consistency & Self-Attribution Guard**: Every major challenge or mechanism highlighted in the abstract/introduction must correspond to actual modeling, analysis, or validation later in the paper; unvalidated minor mechanisms should not be oversold as headline contributions. Cross-check the paper's own proposed method keywords against all literature-review sentences so the paper's own novelty is never mistakenly credited to a cited reference.
   - **Conceptual Honesty & Terminology Consistency**: Keep notation, acronyms, and technical labels consistent across the entire manuscript. Never attach inaccurate mathematical labels (e.g., calling a non-switched system "switched"), and never expose internal development logs (solver status codes, abandoned internal routes, random seed IDs).

2. **Tier 2 — Recommended Defaults (Align by Default, Adapt to Subfield & Language)**
   - Follow the mature IEEE Transactions / control-theory pacing documented in [01_intro_and_full_logic.md](./references/01_intro_and_full_logic.md) and [04_middle_sections_rules.md](./references/04_middle_sections_rules.md): concise high-level abstracts without constraint repetition or micro-flowcharts, funnel-shaped introductions where every paragraph closes with a clear **"Fact → Consequence (So-What)"** link, outcome-driven (non-procedural) contribution bullets, clean mathematical transitions, cohesive ~8–12 line result-discussion paragraphs, concise self-contained captions, and restrained conclusions.
   - Maintain a **Peer-to-Peer (Anti-Didactic) Register**: write for domain peers rather than lecturing beginners—eliminate standalone textbook-primer sentences, hollow "X is therefore important" wrap-ups, and prescriptive `should`/`must`/`does not imply` phrasing in narrative prose.
   - Respect **Language-Specific Norms**: English defaults to objective third-person voice (avoiding `we/I/our/us`), modal moderation (`can`/`may`/`typically`), and passive voice for inanimate technical subjects; Chinese defaults to crisp, natural active/subjectless academic constructions (avoiding “我们/笔者”, AI clichés, run-on clauses, **and unnatural translated “被” passive overuse**).

3. **Tier 3 — Context-Sensitive Advisories (Judge by Subfield)**
   - Lexicon flags in [02_zh_polishing_rules.md](./references/02_zh_polishing_rules.md) and [03_en_style_and_lexicon.md](./references/03_en_style_and_lexicon.md) identify commonly stiff, hyperbolic, Chinglish, or cross-domain ambiguous terms. Always check whether a flagged term is standard terminology in the paper's exact subfield before replacing it.

---

## Scope Modes and Language Paths

Confirm or infer the user's mode and language path at the start of a task:

- **Scope Modes**
  - **Mode 1 — Abstract & Introduction Deep Polish**: Diagnose intro-to-body alignment, then restructure and polish Abstract, Keywords, and Section I (including contributions, organization, and notation if placed there). Preserve the original Title verbatim unless it has a clear grammatical defect or severe >2-line overflow; list optional idiomatic Title alternatives in the revision report for the author to choose.
  - **Mode 2 — Full-Paper Alignment (Default)**: Perform Mode 1 plus full-manuscript logic, notation, tone, and consistency alignment across modeling, theory/proofs, simulation/experiments, captions, and conclusion.

- **Language Paths**
  - **Path ZH (Chinese Polishing)**: Rapid logic restructuring and academic Chinese refinement (ideal for fast structural iteration before English drafting). Read [02_zh_polishing_rules.md](./references/02_zh_polishing_rules.md).
  - **Path EN (English Polishing)**: Full logic audit plus idiomatic IEEE-style English polishing. When an English draft suffers from severe structural disorder, optionally present a brief **Chinese logic diagnosis & restructuring outline** first so the author can approve the logic quickly before rewriting English prose. Read [03_en_style_and_lexicon.md](./references/03_en_style_and_lexicon.md).
  - **Path ZH→EN (Two-Stage Bilingual Workflow)**: Iterate logic and section structure in Chinese first until locked; then cross the "direct-translation gap" into calibrated English directly applying [03_en_style_and_lexicon.md](./references/03_en_style_and_lexicon.md) (splitting run-on Chinese syntax, calibrating register, applying modal/passive conventions, and eliminating translation artifacts).

- **Input Formats**
  - **LaTeX (`.tex` file or project folder)**: Edit source directly (or write to a designated revision copy) preserving all macros, labels, `\ref`/`\eqref`, and `\cite` keys. Support optional blue/red/black review markup.
  - **Word (`.docx`) / Markdown (`.md`) / Plain Text**: Preserve headings, equations, figure/table markers, and citation indices. For **OCR-generated Markdown** (e.g., PaddleOCR/Mathpix), explicitly isolate obvious OCR artifacts (running headers/footers, duplicated equation numbers, garbled symbols) in a separate checklist—**never silently guess or alter damaged equations**.

---

## Standard Polishing Workflow (Round 1)

Execute the following five steps in order:

### Step 1: Full Read & Fact-Lock Inventory
Read the **entire** manuscript first—even in Mode 1—so Abstract and Introduction polishing is grounded in what the paper actually proves and validates. Extract an internal read-only **Fact-Lock Inventory**:
1. Exact research plant/system class, core problem, and real-world/theoretical constraints.
2. Exact proposed mechanism/algorithm components and their claimed scope.
3. Exact theorem/lemma/proposition statements and boundary assumptions.
4. Exact citation keys/numbers and what each reference supports in the original draft.
5. Exact simulation/experimental setups, baselines, figures, tables, and numerical metrics.

### Step 2: Intro-to-Body Logic Diagnosis
Load [01_intro_and_full_logic.md](./references/01_intro_and_full_logic.md) and run the four-point audit:
1. **Head-to-Tail Alignment**: Does Section I's opening match Sections II–V? Flag unused background threads and unforeshadowed later modules.
2. **Causal Chain & Inter-Paragraph Cohesion**: Verify every paragraph connects causally to the next; eliminate standalone paragraphs and unsupported `Therefore`/`Thus`.
3. **Literature Review Purposefulness**: Ensure citations build progressively toward the paper's actual gap rather than listing unrelated papers; verify the paper's own innovation is never attributed to a cited work.
4. **Claim–Model–Validation Closure**: Check that the lead-in paragraph does not repeat the contribution bullets, contributions are cohesive, and every headline claim is substantiated later.

If structural mismatches exist (e.g., an unverified feature promoted in the abstract/contributions, or two contradictory threads), present concise **Options (e.g., Option A / Option B)** to the author rather than silently inventing content.

### Step 3: Structured Rewriting & Style Calibration
Load only the reference files needed for the active path and mode:
- Chinese polishing → [02_zh_polishing_rules.md](./references/02_zh_polishing_rules.md)
- English polishing or ZH→EN bridging → [03_en_style_and_lexicon.md](./references/03_en_style_and_lexicon.md)
- Mode 2 (full paper) → [04_middle_sections_rules.md](./references/04_middle_sections_rules.md)
- Calibration anchors (few-shot before/after) → [05_before_after_examples.md](./references/05_before_after_examples.md)

Rewrite cleanly while preserving 100% of original equations, mathematical conditions, citations, and quantitative findings.

**Mode 2 Full-Paper Safeguard**: When polishing an entire manuscript, edit systematically section by section (Abstract & Sec. I → Modeling → Theory/Proofs → Simulation/Experiments & Captions → Conclusion), preserving every display/inline equation, theorem step, table cell, and reference verbatim unless fixing obvious prose typos, and run the Cross-Section Consistency Audit in [04_middle_sections_rules.md](./references/04_middle_sections_rules.md) before Step 4. Do **not** polish mechanically: in Results/PIL/HIL prose, trim figure-redundant numeric dumps and hardware-datasheet filler when they obscure the takeaway (note deliberate omissions in the Revision Memo), and verify that percentage-point differences are never written as relative `% increase`.

### Step 4: Automated Audit & Conservation Verification
Run [audit_manuscript.py](./scripts/audit_manuscript.py) to compare the original text against the revised text:

```bash
python scripts/audit_manuscript.py --before <original_file> --after <revised_file> --lang <en|zh|auto>
```

Inspect all three output levels:
- `[ERROR]` (Content Conservation): Unexplained changes to equations, citation sets, or quantitative figures—**must be resolved before delivery**.
- `[WARN]` (High-Confidence Style/Format Checks): First-person pronouns, isolated one-off acronyms, blatant AI clichés, non-object `\cite{A} and \cite{B}`, `vs.` in figure titles.
- `[ADVISORY]` (Context-Sensitive Reminders): Potentially stiff/ambiguous words or long sentences—review in context and keep terms that are standard in the paper's subfield.

### Step 5: Structured Delivery
Deliver:
1. The polished manuscript (for LaTeX projects, optionally provide a color-highlighted review build using blue for edits).
2. A concise **Revision & Logic Diagnosis Report** containing:
   - Summary of logic restructuring (especially Abstract & Introduction flow);
   - Major before/after rationale highlights (grouped by category, not tedious line-by-line dumps);
   - Conservation audit verdict (equations, citations, numbers verified intact);
   - **Author-Decision Items**: Logic gaps, unverified claims, or OCR defects flagged without fabrication.

---

## Multi-Round Annotation Revision Loop (Round 2+)

When the author annotates a revised draft (PDF highlights/comments, Word `.docx` comments, or chat bullet list) and returns it for another round:

### Step A: Extract All Annotations
For annotated PDF or Word files, run [extract_annotations.py](./scripts/extract_annotations.py):

```bash
python scripts/extract_annotations.py <annotated.pdf_or_docx> --out annotations.json
```

Read every extracted item (page/location, highlighted text, and comment).

### Step B: Classify and Critically Evaluate Before Editing
Do **not** blindly execute every comment. First classify each annotation along two axes:
1. **Scope**:
   - **Localized**: Applies only to the marked sentence/equation/figure.
   - **Global / Generalizable**: Reflects a terminology, tone, syntax, or formatting preference that applies across the entire manuscript—proactively scan and harmonize all matching occurrences.
2. **Validity / Journal-Standard Assessment**:
   - **Adopt**: Sound improvement in clarity, logic, conciseness, or accuracy.
   - **Adapt / Compromise**: Valid underlying concern, but the suggested literal wording introduces ambiguity, absolute claims (e.g., `always`), or non-standard grammar—propose a cleaner academic alternative and explain why.
   - **Retain & Explain (Push Back Politely)**: Comment conflicts with journal style (e.g., IEEE `[1], [2]` parenthetical citation format), standard mathematical notation (e.g., `\setminus`), or would remove an essential reviewer-defense remark—keep the original text and give a clear technical rationale.

### Step C: Apply Tri-Color Review Markup (LaTeX) or Structured Diff (Markdown/Word)
- **For LaTeX projects** (when the author requests visual review tracking):
  - Define lightweight review macros in the preamble (`\revmod{...}` in blue for adopted revisions; `\revkeep{...}` in red for flagged-but-retained passages; untouched text remains black).
  - Compile and verify zero newly introduced LaTeX/BibTeX warnings or Overfull boxes.
- **For Markdown / Word / Plain Text**:
  - Present a clean revised version plus an item-by-item response table tagged `[Adopted]`, `[Adapted]`, or `[Retained with Rationale]`.

### Step D: Clean Finalization (Strip Review Colors)
Once the author approves the review round, remove all review macros and restore clean monochrome source using [toggle_review_colors.py](./scripts/toggle_review_colors.py):

```bash
python scripts/toggle_review_colors.py --strip <tex_file_or_dir>
```

Re-run `audit_manuscript.py` (and recompile LaTeX if applicable) to confirm a clean submission-ready manuscript.
