# English Academic Style, Translation-Gap Calibration, and IEEE Conventions

Use this reference for **Path EN** (English polishing) and the English refinement stage of **Path ZH→EN**. Every rule is labeled by tier so that polishing remains natural and never forces inappropriate replacements across subfields.

---

## 1. Bridging the "Chinese-to-English Direct Translation Gap"

Even when a manuscript's macro logic is completely clear in Chinese, direct translation routinely introduces four classes of English defects. Actively fix all four:

1. **Sentence Rhythm & Clause Density (Natural Flow Without Over-Merging or Over-Chopping)**
   - *Do not chop mechanically*: Never break cohesive contrastive or cause-effect sentences into flat, declarative statements just to shrink word counts. Good IEEE prose relies on smooth logical subordination (`However`, `Nevertheless`, `Although`, `so that ...`) across natural **18–32 word** sentences.
   - *Avoid over-merging*: When smoothing choppy drafts, do **not** chain 3+ independent citations or 3+ subordinate clauses (`Because ..., ..., with ...` or `..., while ..., and ...`) into heavy **>35–40 word** multi-clause monsters.
   - *Avoid choppy elementary bursts*: Combine fragmented 8–10 word declarative streaks into natural academic flow while keeping each sentence centered on one clear logical link.
   - *Middle sections (Sections II–IV)*: Slightly longer sentences are natural for parameter definitions or multi-metric summaries, while narrative explanations exceeding ~45 words should be reviewed for clarity.
2. **Voice, Passive Mechanism Introduction, & Modal Discipline (Tier 2 Default)**
   - **Zero First-Person Pronouns**: Avoid `we`, `I`, `our`, `us` throughout the manuscript. Use passive voice, objective technical subjects, or `one` (sparingly in proofs: `one obtains`).
   - **Two-Step Passive Pattern for Introducing Technical Mechanisms**: When introducing an established paradigm or defense class in a survey (e.g., event-triggered schemes, secure estimation, observer-based detection), prefer the natural IEEE passive adoption pattern rather than cramped active one-liners:
     - Prefer: `To counter such threats, [mechanism] has been widely adopted/introduced [refs]. In such schemes, [how it operates in passive/clear form]...`
     - Avoid cramped active summaries like `X schemes embed Y to provide Z.` or over-compressed one-clause definitions.
   - **Inanimate Subjects Prefer Passive Voice**: When the grammatical subject is a sensor, event generator, zero-order hold, table, figure, or performance metric, passive constructions generally read more formally:
     - Prefer: `the system state is periodically sampled by the sensor`, `The closed-loop metrics are summarized in Table I`, `secure estimation methods have been adopted to reconstruct...`.
   - **Strict Subject–Verb Logic Check**: Verify that the grammatical subject can physically or logically perform the verb.
   - **Avoid Modal (`can`) Saturation**: Use `can` / `may` purposefully where capability or hedging matters—do **not** spam `can` in every consecutive sentence. Alternate naturally with passive adoption verbs (`have been adopted to`, `have been developed to`, `are used to`).
3. **Academic Restraint, Transitions, & Sparing Use of `because` (Tier 2 Default)**
   - Avoid flat, over-assertive statements where hedging is scientifically more accurate (`DoS attacks can block`, `neglecting X may degrade`, `typically occurs`, `may underestimate`; never use absolute `always` for empirical or adversarial behavior).
   - **Use `because` sparingly**: Avoid sentence-initial `Because ...` and breathless mid-sentence `... because ... while ...` chains. Prefer cleaner academic causal transitions (`Since ...`, `As ...`, `Owing to ...`, `Given that ...`, or a clean two-sentence transition: `...; however, ... To address this issue, ...`).
   - Avoid blunt, flat paragraph/sentence openers (`Existing ...`, `Accounting for ...`, `X outperforms Y` as the very first sentence of the paper). Use natural, varied academic openings—for example:
     - `In recent years, ... have attracted growing attention ...`
     - `Over the past decade, ... have played an increasingly vital role in ...`
     - `With the rapid development of ..., ... have been widely deployed across ...`
     - `Driven by growing requirements for ..., ... have received considerable research interest ...`
     Avoid repeating the exact same opening formula mechanically across different papers; introduce gap sentences softly (`However, ... is often overlooked in existing ...`).
4. **Peer-to-Peer Register (Eliminating Didactic / Textbook Tone — Tier 2 Default)**
   Academic manuscripts are written **by researchers for domain peers**, not as undergraduate lectures. Actively eliminate three common sources of a preachy/didactic tone:
   - **Standalone Textbook-Primer Sentences**: Do not devote full declarative sentences to elementary definitions every reviewer already knows (e.g., explaining in separate sentences that sensors transmit measurements, controllers compute control laws, and actuators apply them, or explaining what a residual detector is). Delete pure filler or compress essential context into a short modifying phrase.
   - **Prescriptive / Lecturing Modals in Narrative Prose**: Replace instructor-like directives (`should be calibrated`, `must be considered together`, `does not imply`, `is therefore important`, `This reflects X, not Y`) with objective analytical statements (`requires balancing ...`, `indicates that ...`, `reflects a trade-off between ...`, `motivates joint selection of ...`). *(Keep `must`/`should` only when stating a strict mathematical or algorithmic requirement.)*
   - **Hollow Moralizing Wrap-Ups**: Replace generic paragraph closings (`"Protecting X is therefore important for Y."`) with the concrete technical tension or failure mode that motivates the next paragraph.
5. **Eliminating Translationese & Register Mismatches**
   - Remove literal Chinese-style openers inside review paragraphs (e.g., `Motivated by this literature` in the middle of a survey paragraph; reserve `Motivated by these issues,` for the single transition into the paper's own contribution).
   - Replace vague dismissive claims (`X has rarely been studied`) with precise gap statements (`existing studies often restrict X to ... or analyze Y and Z in isolation, leaving ... insufficiently addressed`).

---

## 2. Context-Sensitive Lexicon & Expression Guide (Tier 2 / Tier 3)

**Important**: Treat the entries below as **default calibrations, not blind find-and-replace rules**. Always verify whether the original term is standard technical terminology in the paper's specific subfield before changing it.

### 2.1 High-Priority Register & Clarity Improvements (Tier 2 Default)

| Pattern to Watch | Why It Often Weakens IEEE Prose | Preferred Calibrated Expression | Context Exception (Keep When…) |
|---|---|---|---|
| `we / I / our / us` | Informal / non-objective tone | Passive voice, `this paper`, `the proposed ...`, `one obtains` | Target journal explicitly favors active `we` and author requests it |
| `outperform` (esp. opening sentence or repeated) | Blunt / overly assertive opening | `offer clear advantages over`, `achieve better ... than` | Occasional mid-text quantitative comparison if natural |
| `widening its lead over` | Sports/journalistic tone | `with improvements over [X] of ...` | Never appropriate in IEEE technical prose |
| `fair comparison` / `strictly satisfies` / `significantly outperforms` | Defensive or exaggerated self-praise | `For comparison` / `under identical conditions`, `satisfies`, `achieves better ... than` | `significantly` acceptable only when stating statistical significance or consensus background |
| `Theoretical criteria have been derived` | "Theoretical" inadvertently weakens the claim | `Sufficient criteria have been established` | Keep `theoretical` only when explicitly contrasting `theoretical` vs. `experimental` bounds |
| `beyond the idealized model` | Implicitly disparages the paper's own earlier sections | `To further validate the effectiveness and real-time feasibility of the proposed strategy, ...` | Keep only if explicitly performing a model-mismatch study |
| `and identically for ...` | Cryptic shorthand in proofs | `and a similar decomposition holds for ... with A replaced by B` | — |
| `FDI deception` | Redundant (`False Data Injection` already implies deception) | `FDI` / `FDI attacks` | Keep `deception attacks` when used as the primary general class name |

### 2.2 Context-Sensitive Vocabulary Advisories (Tier 3 — Check Subfield First)

| Flagged Word / Phrase | Potential Pitfall | Cleaner Default Alternative | Keep Unchanged When… |
|---|---|---|---|
| `understate` / `state` (as verb meaning "claim") | In control theory, `state` primarily denotes system state $x(t)$ | `may underestimate`, `indicate`, `specify`, `present` | Unambiguous idiomatic use where no state-variable confusion exists |
| `clip / clipped / clipping`, `raw`, `delivered force` | Signal-processing / colloquial register; confuses control readers | `saturate / saturated / saturation`, `unsaturated` / `commanded`, `actual actuator force` | Signal processing, audio/image clipping, or packet-delivery (`delivered packet`) contexts |
| `switched` (system / formulation) | Implies switched plant/controller dynamics when only delay interval or piecewise proof varies | `stochastic time-delay system`, `piecewise Lyapunov–Krasovskii functional` | The plant, topology, or controller genuinely undergoes mode switching |
| `fundamental bottleneck` | Slightly dramatic / stiff | `major constraint`, `key challenge` | — |
| `widely studied` (for deployed mechanisms) | Slightly detached when describing adoption | `widely adopted` | Describing a purely theoretical problem class |
| `error condition is violated` | Ambiguous direction (trigger vs. non-trigger condition) | `error threshold is exceeded` | Formally referring to a constraint violation (e.g., safety bound violated) |
| `conversely,` | Implies strict logical negation rather than parallel contrast | `Meanwhile,`, `In contrast,`, `On the other hand,` | Expressing a true logical converse |
| `Compounding these ...` | Overly literary / heavy opener | `Beyond ...`, `In addition to ...` | — |
| `burst` / `duty cycle` (for DoS intervals) | May sound hardware/PWM-specific or obscure | `interval` / `active duration` | Paper formally studies bursty packet dropouts or periodic PWM-like duty-cycle jamming |
| `outside \mathcal{T}` | Slightly informal in prose | `during non-attack intervals (t \notin \mathcal{T})` | Set-theoretic inline math statements |
| `alongside` | Slightly journalistic | `together with`, `compared with` | — |
| `contrasts` | Slightly stiff for figure descriptions | `compares` | — |
| `payload fabrication` / `telematics domains` | Overly dense / niche IT jargon | `data tampering` / `vehicle subsystems` | Paper is specifically in cybersecurity / automotive telematics |
| `arise naturally` / `naturally emerge` | Abstract or literary phrasing for physical/model constraints | `are imposed by`, `follow directly from`, `are governed by` | Purely mathematical emergence (e.g., asymptotic properties) |
| `certify` / `certified pair` | Ambiguous with cryptographic authentication | `verify` / `verified controller–trigger pair` | Formal certificate-based verification (e.g., barrier certificates, cryptographic certificates) |
| Explicit `LMI` / `LKF` / `H_\infty` in Abstract, Intro, Conclusion | Routine proof machinery can look dated if over-advertised in non-proof prose | `sufficient stability and disturbance-attenuation criteria`, `convex matrix inequalities` | The paper's core novelty *is* a new LMI relaxation, LKF structure, or $H_\infty$ theory |
| Overusing `coupled / decoupled` | Generic buzzword filler | `combined effect`, `to evaluate the contribution of ...`, `independent of` | Describing genuine physical or dynamical state coupling/decoupling |

---

## 3. IEEE Editorial, Mathematical, and LaTeX Craft Rules

1. **IEEE Citation Formatting (Distinguish Grammatical Role)**
   - **Parenthetical / Appositive Citations** (not part of the sentence grammar): Always use IEEE standard comma-separated brackets **`[1], [2]`** (or range `[1]–[3]` via `\usepackage{cite}`), **never** `[1] and [2]` (e.g., `... in modern control engineering [1], [2].`, and inside tables).
   - **Grammatical Object / Subject Citations** (preceded by a preposition or acting as subject): Use **`and`** (e.g., `as studied in [1] and [2]`, `both [1] and [2] consider ...`).
   - **Citation Ordering**: Ensure references are numbered strictly in order of first appearance in the manuscript, with zero unused `.bib` entries.
2. **Zero One-Off Acronyms (Tier 1/2)**
   - Never define an abbreviation `(XYZ)` if `XYZ` is never used again—or only appears once. Spell it out directly or reuse an already-defined general term (e.g., `ECU`, `CAN`).
   - Every acronym defined in the Abstract must be re-defined upon first appearance in the main body (IEEE convention).
3. **No Redundant `the` Before Bare Noun + Equation/System Number**
   - Prefer `system (17)`, `equations (1)`, `model (7)`, `threshold law (14)`, `Theorem 1`, `Fig. 3` over `the system (17)` or `the equation (1)`.
   - *Nuance*: Keep `the` when modifiers precede the noun and English grammar requires determiner support (e.g., `the closed-loop stochastic system (17)` is natural if `closed-loop stochastic` heavily modifies it, though `closed-loop system (17)` is even cleaner).
4. **Complete Predicates in Mathematical Condition Clauses**
   - In clauses introduced by `if`, `since`, `when`, or `whenever` followed by an equation or inequality, append **`holds`** for grammatical completeness:
     - `if E(l_k h) + E(s_k h) = 0 holds`
     - `Since a_1 - (a_1+a_2)\rho > 0 holds`
5. **Disambiguating Mathematical Phrases**
   - Avoid compressed phrases that invite misreading (e.g., write `the quadratic state-derivative term` instead of `the quadratic derivative`, which can be misread as a second-order derivative).
   - Keep symbol usage uniform (`z(t)` vs. `z`, `x_k` vs. `x`). Avoid abstract verbal pointers (`the first entry`, `the second quantity`) when naming the variable explicitly (`z_1(t) = \ddot{z}_s(t)`) is immediately clear.
6. **Percentage vs. Percentage-Point Precision & Small-Baseline Framing**
   - Distinguish **percentage points** (`pp` / `percentage points`: `0.45% - 0.21% = 0.24 percentage points`) from **relative percentage change** (`(9.04 - 4.28)/4.28 = +111%`). Never write a percentage-point delta as `+0.24% increase`.
   - When comparing two tiny execution times or CPU shares (e.g., both `< 1%` of the sampling period), anchor the prose to **control-cycle utilization and available headroom** (e.g., `leaving over 99.5% of each control cycle available`) rather than presenting a ratio or delta that makes negligible overhead sound disproportionately large—while keeping the exact numbers visible and honest.
7. **LaTeX Layout Hygiene (When Editing `.tex`)**
   - Add `\noindent` after figures or equations when the continuing text is not a new logical paragraph.
   - Use `flalign*` (or cleanly aligned `align*`) for long multi-row matrix block definitions so columns left-align cleanly without Overfull `\hbox` warnings.
   - Number displayed equations consistently (leave only pure matrix-definition display blocks unnumbered when appropriate).
   - Never break a short `Conclusion` across awkward floating figures/pages; keep final bibliography layout clean without forced ugly stretching.
