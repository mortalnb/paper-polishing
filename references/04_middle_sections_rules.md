# Middle-Section & Full-Paper Consistency Guide (Sections II–V/VI)

Use this reference in **Mode 2 (Full-Paper Alignment)** so that the entire manuscript maintains the same disciplined logic, peer-to-peer register, mathematical honesty, and readability established in the Abstract and Introduction—across LMI, algebraic, probabilistic, optimization, and estimation subfields alike.

---

## 1. Problem Formulation & System Modeling (Typically Section II / III)

1. **Subfield-Adaptive Derivation Flow**
   - When the paper models a **physical plant** (mechanical, electrical, electro-hydraulic, vehicular, aerospace), present the governing physical equations first, then define the state vector and cast into state-space form.
   - When the paper starts directly from an **abstract discrete/continuous state-space, estimator, or multi-agent graph model**, preserve that direct mathematical entry point—never force artificial physical-law derivations.
   - Keep modeling sections **symbolic**: defer concrete numerical plant/simulation parameters and attack timing lists to the Simulation/Experiment setup section (avoid placing a large numerical parameter table prematurely in Problem Formulation).
2. **Cut Textbook Boilerplate Motivations**
   - Skip routine textbook explanations of standard modeling tricks (e.g., "To cast the discrete sequence into a continuous-time framework, adopting the standard input-delay approach..."). State the mathematical construction directly (`Partition the time axis [0,\infty) into ...`).
   - Inside `Assumption` environments, state the mathematical assumption directly without padding it with motivational clauses (`To evade detectors, ...`).
3. **Disciplined, Peer-to-Peer `Remark` Environments**
   - Every `Remark` must answer a concrete reviewer question or clarify a non-obvious modeling, numerical, or theoretical boundary (e.g., why a modeling choice reduces conservatism, clarifies applicability scope, or differs from published baselines).
   - **Never compare against abandoned internal drafts**—readers have no visibility into prior unpublished attempts; contrast only with established published baselines.
   - **Never include forward section spoilers** ("which lays the foundation for Section III-B").
   - **Use numbered `enumerate` lists** inside a Remark that highlights 3+ distinct technical properties, rather than burying `First, ... Second, ... Third, ...` in a dense prose block.
   - Remove redundant opening sentences that merely repeat the equation immediately above.
   - **Eliminate Didactic / Prescriptive Tone in Remarks**: Remarks in engineering drafts frequently drift into lecturing instructions (`the controller should also enforce...`, `parameters must be tuned...`, `weight and horizon must be selected jointly`). Unless stating a strict mathematical/algorithmic precondition, reframe objectively as an analytical property or design trade-off (`Under finite perturbations, imposing ... limits error amplification`; `Threshold selection balances false alarms against missed detections, motivating joint selection of ...`).
4. **Place Proof-Only Inequalities Inside the Proof**
   - Do not leave an isolated auxiliary inequality hanging in Section II if it is only used during a theorem proof later—introduce it directly where it is invoked in the proof.
5. **Respect Classical Lemma Formulations**
   - State standard lemmas (e.g., Jensen's inequality, Reciprocal Convex / Park inequality, Schur complement, generalized sector condition, Young's inequality) using their canonical names and textbook forms. Avoid inventing non-standard lemma names or silently merging two classical lemmas in a way that triggers referee confusion.
6. **Avoid Over-Repeating Narrow Physical Modifiers**
   - If a specific physical implementation detail (e.g., actuator chamber geometry) motivates a constraint, state it once clearly where the constraint is introduced rather than repeating it in every subsection.

---

## 2. Theoretical Analysis, Theorems, and Proofs (Typically Section III / IV)

1. **Subfield-Adaptive Layered Theorem Syntax (Eliminate 20-Line Inverted Sentences)**
   Structure every Theorem / Proposition / Corollary into clean, scannable stages adapted to the theorem's actual mathematical form (LMI, algebraic, probabilistic, optimization, or Lyapunov):
   1. **System & Scope**: `Consider system (X) under ...` / `Suppose ...`
   2. **Given Parameters & Assumptions**: `Given [known matrices/scalars/distributions/assumptions], ...`
   3. **Sufficient Conditions / Existence**: `if [algebraic rank conditions / probability assumptions / existence of symmetric positive-definite matrices satisfying the following inequalities] hold:`
   4. **Compact Display Equations & Block Definitions** (left-aligned cleanly without Overfull lines).
   5. **Conclusion**: `Then [exact stability / boundedness / recovery / error-bound / co-design guarantee] ...` (put complex final performance expressions in an unnumbered display equation rather than cramping them inline).
2. **Proof Preservation & Polish Discipline (Critical Mode 2 Guardrail)**
   - **Never compress away substantive derivation steps**:
     - For **substantive algebraic, probabilistic, estimation, or primary stability proofs**, preserve **100% of mathematical steps, intermediate identities, equations, and logical deductions**. Polish only the surrounding prose: open directly with the mathematical construction (delete empty motivational preambles), remove decorative adjectives on matrix blocks (`where ...`), fix awkward grammar, and replace colloquial shorthand (`using a standard trick`, `expanding directly yields`, `and identically for ...`) with formal mathematical prose (`a similar decomposition holds for ... with A replaced by B`).
     - Only for **routine follow-up co-design / congruence-transformation proofs** (where an analysis theorem has already been proved in full and the synthesis proof merely applies a standard congruence matrix, variable substitutions, and Schur complement) is tight compression (~12–20 lines) appropriate—still preserving every transformation matrix and inequality rigorously.
   - **Never alter or "repair" equations silently** (especially in OCR Markdown inputs): preserve every display and inline equation verbatim and log suspected OCR/typo defects in the Author-Decision / OCR Checklist.
3. **Eliminate Solver & Debug Logs**
   - Remove internal software/solver audit artifacts from the main paper (e.g., `problem=0`, solver residual checks, internal ellipsoid inclusion ratios, spectral abscissa sanity checks, random seed IDs like `seed 20250101`).
   - Do not keep a weak, defensive standalone subsection just to explain parameter search or solver conservatism; integrate a single clear, honest sentence into the Simulation Setup where the gain/parameters are presented.
4. **Match Technical Depth to Clear Exposition**
   - Prefer clean algebraic descriptions (e.g., `inside the level set v^T P_i v \le \rho`) over unnecessary geometric jargon when both convey the exact same mathematical condition.
   - Keep `Remark` items that protect against predictable reviewer challenges (e.g., how a matrix inequality becomes convex for a fixed gain, how a finite-energy result specializes to persistent regimes, or exact applicability boundaries such as open-loop stability or unsaturated control).

---

## 3. Simulation Results, Experiments, and Figures/Tables (Typically Section IV / V)

1. **Clean Setup Paragraph**
   - Present plant parameters, disturbance/noise profiles, attack/network settings, and selected controller/algorithm parameters concisely in one place.
   - Show brief arithmetic derivation for derived physical durations when helpful (e.g., `l/v_0 = 0.80/2.77 \approx 0.29 s`).
   - Omit implementation trivia (`5,000 steps`, `fourth-order Runge-Kutta`, long explicit lists of attack timestamp intervals already shaded in figures). State simply `the simulation duration is 10 s` (or `each trial spans 200 steps`) and reference the shaded regions/markers in the figures.
   - Report stochastic experiments cleanly as `a representative realization and N-trial mean ± standard-deviation statistics` (or `M Monte Carlo trials`).
2. **The "Goldilocks" Rule for Table & Figure Analysis (~8–12 Line Cohesive Paragraph)**
   - **Avoid too dry**: Never write a bare 2-line pointer ("Table I summarizes the metrics.") that leaves readers to mine the table themselves.
   - **Avoid too bloated**: Never write a 25-line `First, ... Second, ... Third, ... Fourth, ...` bullet-in-prose laundry list that repeats every table cell verbatim.
   - **Sweet spot**: Write one tight, flowing ~8–12 line paragraph extracting the 3–4 headline quantitative takeaways (primary gain, margin over baselines, degradation resilience or trade-off, constraint satisfaction & cost), letting the table carry the full numbers.
   - **Figure-Grounded Restraint**: When a figure already displays granular values (e.g., exact step counts, RMS error, and multiple safety bounds inside a plot inset), state the physical/closed-loop conclusion directly instead of cramming 4–5 numbers into a single overloaded sentence.
   - **Objective Trade-Off Framing (No Telegraphed Tuning or Lecturing)**: Never write self-congratulatory monotonic ordering slogans ("confirming the physically consistent ordering Nominal > Single-Attack > Hybrid > Passive") that make results look hand-tuned, and avoid lecturing readers with prescriptive warnings (`A smaller input norm alone does not imply...`; `these results do not prove superiority in every metric`; `This reflects X, not Y`). Frame trade-offs neutrally and analytically (`indicating a trade-off between regulation accuracy and control effort at elevated noise levels`; `reflecting open-loop fallback rather than active correction`).
3. **Experimental / PIL / HIL Subsections — Anti-Datasheet Discipline**
   - When a control-theory paper includes hardware-in-the-loop (HIL), processor-in-the-loop (PIL), or experimental validation, **never slip into a hardware-engineer datasheet report**.
   - Strip unnecessary hardware trivia (clock frequencies like `100 MHz 32-bit processor`, Flash/SRAM byte counts, baud rates, frame byte/bit quantization minutiae, compiler/code-generator brand names, cycle-counter register names like `DWT`, `WCET`, `UART`, `ANSI C`) unless those hardware specs or memory footprints are the actual research subject.
   - Strictly obey **zero one-off acronyms**: mention the specific microcontroller model once when introducing the testbed, then refer cleanly to `ECU` / `processor` and `CAN` / `network`.
   - Focus the prose and figure strictly on the **core control-paper narrative**: (1) real-hardware closed-loop equivalence / feasibility, and (2) modest computational overhead framed against the **sampling-period budget and remaining headroom** (never confuse a percentage-point delta with a relative `% increase`, and avoid juxtaposing two negligible microsecond figures as a relative surge when both consume `< 1%` of the cycle) exchanged for substantial performance or communication gains.
4. **Figure Titles, Legends, and Captions**
   - **In-figure subplot titles**: State strictly **what is plotted**—keep them ultra-clean; **avoid `vs.` / `versus`, `(10-seed bars)`, or embedded percentage conclusions** inside subplot titles.
   - **In-figure legends**: Place shaded-region meanings (e.g., `DoS interval`, `Saturation zone`) directly inside the figure legend rather than bloating captions.
   - **Captions**: Keep captions concise (1–2 lines) yet **independently self-contained** (replace `vs.`/`versus` with `and` / `under varying ...` / `compared with`; place relative baselines, trial counts, and clear `(a)...; (b)...` descriptions in the caption).
   - **Terminology & Typography Parity**: Ensure labels inside figures (`trial` vs. `seed`, mechanism acronym, font weights) match the body text 100%.

---

## 4. Conclusion (Final Section)

- Keep to **one concise, cohesive, restrained paragraph** (~130–160 English words or ~180–260 Chinese characters). When a draft splits Conclusion into 3 choppy mini-paragraphs, merge smoothly into one unified paragraph without losing any genuine finding or honest trade-off.
- Mirror the Title and Abstract's exact method naming, scope, and claims **without** repeating raw simulation percentages, solver details, or hardware datasheet specs.
- Avoid weakening qualifiers (`Theoretically, ...`).
- Keep **Future Work** broad and strategic (e.g., higher-degree-of-freedom systems, nonlinear uncertainties, communication disturbances, or more complex attack scenarios) rather than tying it rigidly to a narrow hardware setup or one trivial extension.

---

## 5. Paper-Wide Cross-Section Consistency Audit (Mandatory in Mode 2)

Before finishing a Mode 2 pass, run a dedicated cross-section parity check from Title through Conclusion:

1. **Method & Concept Naming Parity**: Confirm that Title, Abstract, Section I, Method Sections (II–III), Simulation (IV–V), and Conclusion use the **exact same name** for the proposed strategy and its core components (never renaming the method in the Conclusion).
2. **Full-Paper Acronym Lifecycle**:
   - Re-define Abstract acronyms upon first body appearance (IEEE convention);
   - Never re-define an already-defined acronym later in the body;
   - Eliminate all one-off acronyms (`[WARN] style.one_off_acronyms`) across the entire paper.
3. **Cross-Section Assumption–Validation Parity**: Confirm that assumptions stated in Theorems/Remarks (e.g., unsaturated control, open-loop stability, bounded disturbance, exact delay bounds) agree with Simulation/Experiment settings—flag any tension in Author-Decision Items without fabricating reconciliations.
4. **Reference & Number Conservation**: Verify all `\ref`/`\eqref`/figure/table references remain valid and run `audit_manuscript.py --before <orig> --after <revised>` to confirm **`ERROR: 0`** (100% conservation of display equations, citations, and quantitative results).
5. **Bilingual Parity (When Maintaining ZH + EN Pair)**: Keep Remark counts/numbering, section structure, and technical scope synchronized across Chinese and English versions.
