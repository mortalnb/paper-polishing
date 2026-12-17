# paper-polishing

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-4f46e5)](./SKILL.md)
[![Domains](https://img.shields.io/badge/Domain-Control%20%7C%20NCS%20%7C%20MAS%20%7C%20CPS-0ea5e9)](#scope--target-domains)
[![Languages](https://img.shields.io/badge/Bilingual-English%20%26%20%E4%B8%AD%E6%96%87-10b981)](#language-paths--scope-modes)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](./LICENSE)

An open-source AI agent skill for **logic restructuring, bilingual (Chinese/English) academic polishing, and multi-round annotation revision** of research manuscripts in control theory, networked control systems (NCS), multi-agent systems (MAS), cyber-physical systems (CPS), state estimation, and related engineering-theory fields.

> **Core Guarantee**: Restructure logic, eliminate translationese and didactic tone, and align full-manuscript IEEE academic style **without adding any new research claims, mathematical assumptions, citations, or experimental results**.

---

## Why This Skill?

Generic LLM paraphrasing prompts routinely fail on engineering-theory manuscripts in four ways:

| Common Failure Mode | How `paper-polishing` Solves It |
|---|---|
| **Hollow or Disconnected Introductions** — opening paragraphs mismatch later modeling/experiments; literature reviews list papers without building a gap | **Mandatory Intro-to-Body Logic Audit** reads the *entire* paper first, builds a coverage matrix, enforces source-grounded *Fact → Consequence* links, and flags mismatches without inventing patches |
| **The Chinese → English Translation Gap** — even after logic is locked in Chinese, direct translation produces run-on clauses, stiff vocabulary, and IEEE formatting slips | **Two-Stage Bilingual Workflow (`ZH → EN`)** separates rapid Chinese logic iteration from English peer-to-peer register calibration, passive/modal balance, and natural Chinese voice (zero translated “被” overuse) |
| **Didactic Tone & Datasheet Drift** — elementary textbook-primer sentences, lecturing `should/must` phrasing, or hardware/PIL sections written like datasheets | **Peer-to-Peer Register & Middle-Section Alignment** removes textbook fillers, fixes both over-nested and overly choppy sentences, and aligns Modeling, Proofs, Simulations, Captions, and Conclusion |
| **Silent Fabrication by LLMs** — models invent unverified mechanisms, alter theorem assumptions, drop citations, or hallucinate numbers | **Three-Tier Governance + Automated Conservation Audit** (`scripts/audit_manuscript.py`) verifies 100% conservation of equations, citations, and quantitative figures before delivery |

---

## Quick Installation

`paper-polishing` follows the portable `SKILL.md` standard and works across **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and other `SKILL.md`-compatible coding/writing agents.

### Option 1: Install via `skills` CLI (if available)
```bash
npx skills add mortalnb/paper-polishing
```

### Option 2: Workspace-Level Install (Recommended for Manuscript Repos)
Clone directly into your paper repository so the agent discovers the skill automatically:

```bash
# Antigravity / generic .agents convention
git clone https://github.com/mortalnb/paper-polishing.git .agents/skills/paper-polishing

# Claude Code convention (alternative)
git clone https://github.com/mortalnb/paper-polishing.git .claude/skills/paper-polishing
```

### Option 3: Global Machine-Wide Install
```bash
# Antigravity global skills directory
git clone https://github.com/mortalnb/paper-polishing.git ~/.gemini/config/skills/paper-polishing

# Claude Code global skills directory
git clone https://github.com/mortalnb/paper-polishing.git ~/.claude/skills/paper-polishing
```

### Python Helper Dependencies
Core auditing (`audit_manuscript.py`), Word `.docx` text/comment parsing, and LaTeX review-color stripping (`toggle_review_colors.py`) rely **only on the Python 3 standard library**. For PDF annotation extraction (`extract_annotations.py`), install one PDF backend:

```bash
pip install pymupdf   # recommended (extracts exact highlighted text + comments)
# or: pip install pypdf
```

---

## Workflow Overview

```mermaid
flowchart LR
    A["Input Manuscript<br/>(.tex / .docx / OCR .md / text)"] --> B["Step 1: Full Read<br/>& Fact-Lock Inventory"]
    B --> C["Step 2: Intro-to-Body<br/>Logic Diagnosis"]
    C --> D["Step 3: Tiered Rewrite<br/>(ZH / EN / ZH→EN)"]
    D --> E["Step 4: audit_manuscript.py<br/>Conservation & Style Check"]
    E --> F["Step 5: Polished Draft<br/>+ Diagnosis Memo"]
    F --> G["Author PDF / Word<br/>Annotations"]
    G --> H["extract_annotations.py<br/>Localized vs. Global + Eval"]
    H --> I["Tri-Color LaTeX Review<br/>(Blue / Red / Black)"]
    I --> J["toggle_review_colors.py<br/>Clean Monochrome Submission"]
```

---

## Language Paths & Scope Modes

### Scope Modes
- **Mode 1 — Abstract & Introduction Deep Polish**: Full-manuscript read + intro-to-body audit, followed by deep restructuring and polishing of Abstract, Keywords, and Section I (preserving the original Title verbatim by default, with optional suggestions listed in the memo).
- **Mode 2 — Full-Paper Alignment *(Default)***: Mode 1 plus full-manuscript alignment across Problem Formulation, Theorems/Proofs (preserving substantive derivations verbatim), Remarks, Simulation/Experimental Discussions, Figure/Table Captions, Conclusion, and a mandatory paper-wide cross-section consistency audit (method naming, acronym lifecycle, assumption–validation parity, and symbol overloading).

### Language Paths
| Path | Best For | Key Focus |
|---|---|---|
| **Path ZH** | Chinese drafts & rapid early-stage structural iteration | Fast logic restructuring, eliminating AI clichés and run-on clauses, preserving natural active/subjectless academic Chinese |
| **Path EN** | English drafts targeting IEEE Transactions / Automatica / SCI journals | Logic audit + peer-to-peer IEEE register, passive mechanism framing, modal restraint, balanced rhythm, IEEE citation/acronym hygiene |
| **Path ZH→EN** | Locking macro logic in Chinese before drafting English | Iterate logic quickly in Chinese first, then bridge directly into idiomatic English without translationese |

### Supported Input Formats
- **LaTeX projects (`.tex` file or folder)**: Preserves macros, `\label`/`\ref`/`\eqref`, `\cite` keys, and math environments; supports optional LaTeX tri-color review markup (`\revmod` blue / `\revkeep` red) and one-command stripping.
- **Word documents (`.docx`)**: Native text and comment-range extraction without external plugins.
- **OCR-exported Markdown (`.md`) & plain text**: Automatically isolates OCR artifacts (running headers, stacked equation numbers, line-break hyphens, garbled symbols) in a separate checklist—**never silently guesses damaged math**.

---

## Prompt Cookbook (Copy & Paste)

### 1. Abstract & Introduction Deep Polish (Mode 1, English)
> Use the `paper-polishing` skill in **Mode 1 (Path EN)** on `manuscript/`. Diagnose intro-to-body consistency first, polish the Abstract and Section I without adding any new research content, run the conservation audit script, and list any structural gaps for me to decide.

### 2. Full-Paper Style & Logic Alignment (Mode 2, Default)
> Use `paper-polishing` (**Mode 2**, **Path EN**) to align the full manuscript in `manuscript/` (Abstract through Conclusion). Keep all equations, citations, and numerical results strictly conserved, and deliver a concise diagnosis memo.

### 3. Chinese Logic Iteration → Idiomatic English (`Path ZH → EN`)
> First use `paper-polishing` in **Path ZH** to restructure and polish the logic of my Chinese draft `draft_zh.md`. Wait for my confirmation on the Chinese logic before converting and calibrating it into IEEE-style English.

### 4. Polishing an OCR-Exported Manuscript (No LaTeX Source Available)
> Use `paper-polishing` (**Mode 1**) on `paper_ocr.md`. Read the full file for Fact-Lock, polish the Abstract and Introduction cleanly, isolate any OCR defects in a separate checklist, and do not modify equations.

### 5. Multi-Round PDF / Word Annotation Revision
> I annotated the revised draft in `draft_annotated.pdf` (or `draft_annotated.docx`). Use `paper-polishing` to extract all annotations, separate localized fixes from global rules, critically evaluate each comment before editing, and mark adopted edits in blue and retained passages in red.

### 6. Final Monochrome Cleanup
> This review round looks good—use `paper-polishing` to strip all review color macros and run the final conservation and style audit.

---

## Three-Tier Governance (Zero Overfitting)

Rules are intentionally stratified so the skill adapts smoothly across control and engineering-theory subfields without forcing rigid templates:

1. **Tier 1 — Hard Invariants (Strict)**: Zero fabricated research claims/assumptions/citations/numbers; explicit boundary between source-grounded *logic explicitization* and fabrication; flag gaps instead of patching them; guard against self-attribution errors in literature reviews; maintain conceptual honesty.
2. **Tier 2 — Recommended Defaults (Adaptive)**: Concise 4–6 sentence high-level Abstracts (~120–160 EN words / ~200–280 ZH chars), funnel Introductions with balanced sentence rhythm (~18–25 words average without mechanical chopping), peer-to-peer anti-didactic register, outcome-driven contributions, ~8–12 line cohesive result discussions, anti-datasheet experimental reporting, and restrained Conclusions.
3. **Tier 3 — Context-Sensitive Advisories (Subfield-Aware)**: Lexicon reminders (e.g., `switched`, `clip/raw`, `burst`, `LMI/LKF` in non-proof prose, `state` as a verb) are checked against the paper's actual subfield and kept untouched whenever standard in context.

---

## Helper Scripts CLI Reference

All scripts are located under [`scripts/`](./scripts/) and can be invoked either automatically by the agent or manually from the terminal:

```bash
# 1. Extract highlights and comments from an annotated PDF or Word (.docx) file
python scripts/extract_annotations.py path/to/annotated.pdf --out annotations.json
python scripts/extract_annotations.py path/to/annotated.docx --out annotations.json

# 2. Verify content conservation (before vs. after) and run three-tier style audit
#    Exit code 0 = zero [ERROR] conservation failures; Exit code 2 = conservation error detected
python scripts/audit_manuscript.py --before orig.tex --after revised.tex --lang en
python scripts/audit_manuscript.py --before orig_zh.md --after revised_zh.md --lang zh

# 3. Single-file pre-polish diagnostic scan (language auto-detected)
python scripts/audit_manuscript.py --after draft.md --lang auto --json-out audit.json

# 4. Inject or strip LaTeX tri-color review macros (\revmod blue, \revkeep red)
python scripts/toggle_review_colors.py --init-macros path/to/main.tex
python scripts/toggle_review_colors.py --strip path/to/manuscript/ --dry-run
python scripts/toggle_review_colors.py --strip path/to/manuscript/
```

---

## Repository Structure

```text
paper-polishing/
├── SKILL.md                             # Main agent workflow, governance tiers, and revision loop
├── README.md                            # Documentation, installation, and prompt cookbook
├── LICENSE                              # MIT License
├── .gitignore
├── references/
│   ├── 01_intro_and_full_logic.md       # Intro-to-body audit matrix & section logic blueprints
│   ├── 02_zh_polishing_rules.md         # Chinese logic iteration & academic writing conventions
│   ├── 03_en_style_and_lexicon.md       # English register, anti-didactic rules & IEEE style guide
│   ├── 04_middle_sections_rules.md      # Modeling, Theorems/Proofs, Simulation, Captions, Conclusion
│   └── 05_before_after_examples.md      # De-identified synthetic before/after calibration anchors
└── scripts/
    ├── extract_annotations.py           # PDF (PyMuPDF/pypdf) & DOCX XML annotation extractor
    ├── audit_manuscript.py              # Conservation verifier + bilingual style/rhythm linter
    └── toggle_review_colors.py          # Nested-brace-safe LaTeX review color initializer/stripper
```

---

## Customization for Specific Venues

Because reference guides are modularly separated under `references/`, you can tailor the skill to a specific journal or lab convention without rewriting `SKILL.md`:
- **Target journal requires quantitative numbers in the Abstract** → relax Step 5 in `references/01_intro_and_full_logic.md`.
- **Target journal prefers active `we`** → adjust Voice defaults in `references/03_en_style_and_lexicon.md`.
- **Domain-specific glossary** → append fixed term mappings in `references/02_zh_polishing_rules.md` or `references/03_en_style_and_lexicon.md`.

---

## 中文简要说明

`paper-polishing` 是一个面向控制理论、网络化控制系统（NCS）、多智能体系统（MAS）、信息物理系统（CPS）及状态估计等工程理论方向论文的开源 AI Agent Skill，支持 **LaTeX / Word / OCR Markdown / 纯文本**，核心能力包括：

1. **零新增实质科研内容**：先通读全稿锁定研究事实、公式、引文与数据，严禁编造新机理/假设/结论；发现头尾脱节、定理与仿真边界冲突或 OCR 破损时仅在报告中给出决策选项而不代补。
2. **中英文双语与双模式**：支持 **模式 1（摘要与引言深度重构）** 与 **模式 2（全篇逻辑与风格对齐，默认）**；支持纯中文润色、纯英文精校，以及 **“先用中文快速定逻辑骨架 → 再跨直译鸿沟转地道 IEEE 英文”** 的两阶段闭环。
3. **多轮批注迭代闭环**：配套脚本可一键提取带批注 PDF/Word 中的高亮文本与意见，先区分局部与全局意见并辩证评估合理性，支持 LaTeX 蓝/红/黑三色修订对照及定稿一键清色。
4. **自动化守恒与风格体检**：内置 `audit_manuscript.py` 脚本自动校验改前后公式、引文、数值守恒，并分级提示说教句式、长短句节奏、孤立一次性缩写及语境敏感词。

---

## License

Released under the [MIT License](./LICENSE).
