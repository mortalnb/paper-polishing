# Middle-Section & Full-Paper Consistency Guide (Sections II–V/VI)

Use this reference in **Mode 2 (Full-Paper Alignment)** so that the entire manuscript maintains the same disciplined logic, restraint, and readability established in the Abstract and Introduction.

---

## 1. Problem Formulation & System Modeling (Typically Section II)

1. **Physical/Mathematical Derivation Flow**
   - Present governing physical equations (e.g., differential/difference equations) first, then define the state vector and cast into state-space form.
   - Keep Section II **symbolic**: defer concrete numerical plant parameters, simulation durations, and attack timing lists to the Simulation/Experiment setup section (avoid placing a large numerical parameter table prematurely inside Problem Formulation).
2. **Cut Textbook Boilerplate Motivations**
   - Skip routine textbook explanations of standard modeling tricks (e.g., "To cast the discrete sequence into a continuous-time framework, adopting the standard input-delay approach..."). State the mathematical construction directly (`Partition the time axis [0,\infty) into ...`).
   - Inside `Assumption` environments, state the mathematical assumption directly without padding it with motivational clauses (`To evade detectors, ...`).
3. **Disciplined Use of `Remark` Environments**
   - Every `Remark` must answer a concrete reviewer question or clarify a non-obvious modeling/theoretical distinction (e.g., why a specific modeling choice reduces conservatism or differs from periodic/static assumptions in cited literature).
   - **Never compare against abandoned internal drafts**—readers have no visibility into prior unpublished attempts; contrast only with established published baselines.
   - **Never include forward section spoilers** ("which lays the foundation for Section III-B").
   - **Use numbered `enumerate` lists** inside a Remark that highlights 3+ distinct technical properties, rather than burying `First, ... Second, ... Third, ...` in a dense prose block.
   - Remove redundant opening sentences that merely repeat the equation immediately above.
4. **Place Proof-Only Inequalities Inside the Proof**
   - Do not leave an isolated auxiliary inequality hanging in Section II if it is only used during the Lyapunov/stability proof in Section III—introduce it directly where it is invoked in the proof.
5. **Respect Classical Lemma Formulations**
   - State standard lemmas (e.g., Jensen's inequality, Reciprocal Convex / Park inequality, Schur complement, generalized sector condition) using their canonical names and textbook forms. Avoid inventing non-standard lemma names or silently merging two classical lemmas in a way that triggers referee confusion.
6. **Avoid Over-Repeating Narrow Physical Modifiers**
   - If a specific physical implementation detail (e.g., electro-hydraulic chamber geometry) motivates a constraint, state it once clearly where the constraint is introduced rather than repeating it in every subsection.

---

## 2. Theoretical Analysis, Theorems, and Proofs (Typically Section III / IV)

1. **Layered Theorem Syntax (Eliminate 20-Line Inverted Sentences)**
   Structure every Theorem / Proposition into clean, scannable stages:
   1. **System & Scope**: `Consider system (X) under ...`
   2. **Given Parameters**: `Given [known matrices/scalars], ...`
   3. **Decision Variables**: `suppose there exist [symmetric positive-definite matrices ..., real matrices ..., positive scalars ...] satisfying the following matrix inequalities:`
   4. **Compact Display Equations & Block Definitions** (left-aligned cleanly without Overfull lines).
   5. **Conclusion**: `Then system (X) is [stability/performance property] ...` (put complex final performance formulas like $\tilde{\gamma}$ in an unnumbered display equation rather than cramping them inline).
2. **Concise, Formal Proofs**
   - Open proofs directly with the mathematical construction (`Construct the Lyapunov–Krasovskii functional ...` or `Define the error vector ...`); delete filler motivational preambles.
   - Introduce matrix blocks cleanly (`where ...`) without decorative adjectives ("where the core diagonal blocks...").
   - Use strictly formal algebraic justifications for bounding/relaxation steps; eliminate colloquial shorthand ("using a standard trick", "expanding directly yields", "and identically for ...").
   - Keep routine co-design / congruence-transformation proofs compact (~12–20 lines): state the congruence matrix, variable substitutions, Schur complement, and bounding inequalities rigorously without textbook-length step-by-step algebra.
3. **Eliminate Solver & Debug Logs**
   - Remove internal software/solver audit artifacts from the main paper (e.g., `problem=0`, solver residual checks, internal ellipsoid inclusion ratios, spectral abscissa sanity checks, random seed IDs like `seed 20260724`).
   - Do not keep a weak, defensive standalone subsection just to explain parameter search or solver conservatism; integrate a single clear, honest sentence into the Simulation Setup where the gain/parameters are presented.
4. **Match Technical Depth to Clear Exposition**
   - Prefer clean algebraic descriptions (e.g., `inside the level set v^T P_i v \le \rho`) over unnecessary geometric jargon when both convey the exact same mathematical condition.
   - Keep `Remark` items that protect against predictable reviewer challenges (e.g., how a matrix inequality becomes convex for a fixed gain, or how a finite-energy result specializes to persistent/periodic regimes).

---

## 3. Simulation Results, Experiments, and Figures/Tables (Typically Section IV / V)

1. **Clean Setup Paragraph**
   - Present plant parameters, disturbance profile, attack/network settings, and selected controller/algorithm parameters concisely in one place.
   - Show brief arithmetic derivation for derived physical durations when helpful (e.g., `l/v_0 = 0.80/2.77 \approx 0.29 s`).
   - Omit implementation trivia (`5,000 steps`, `fourth-order Runge-Kutta`, long explicit lists of 9 attack timestamp intervals that are already shaded in figures). State simply `the simulation duration is 10 s` and reference the shaded regions in the figures.
   - Report stochastic experiments cleanly as `a representative realization and N-trial mean ± standard-deviation statistics`.
2. **The "Goldilocks" Rule for Table & Figure Analysis (~8–12 Line Cohesive Paragraph)**
   - **Avoid too dry**: Never write a bare 2-line pointer ("Table I summarizes the metrics.") that leaves readers to mine the table themselves.
   - **Avoid too bloated**: Never write a 25-line `First, ... Second, ... Third, ... Fourth, ...` bullet-in-prose laundry list that repeats every table cell verbatim.
   - **Sweet spot**: Write one tight, flowing ~8–12 line paragraph extracting the 3–4 headline quantitative takeaways (primary performance gain, margin over baselines, degradation resilience, constraint satisfaction & communication/cost efficiency), letting the table carry the full numbers.
   - **Let Data Speak Without Telegraphed Tuning or Lecturing**: Never write self-congratulatory monotonic ordering slogans ("confirming the physically consistent ordering Nominal > Single-Attack > Hybrid > Passive") that make results look hand-tuned, and avoid lecturing readers with prescriptive warnings ("A smaller input norm alone does not imply..."; "these results do not prove superiority in every metric")—frame trade-offs objectively (`indicating a trade-off between regulation accuracy and control effort at elevated noise levels`).
3. **Experimental / PIL / HIL Subsections — Anti-Datasheet Discipline**
   - When a control-theory paper includes hardware-in-the-loop (HIL), processor-in-the-loop (PIL), or experimental validation, **never slip into a hardware-engineer datasheet report**.
   - Strip unnecessary hardware trivia (clock frequencies like `100 MHz 32-bit processor`, baud rates, frame byte/bit quantization minutiae, compiler/code-generator brand names, cycle-counter register names like `DWT`, `WCET`, `UART`, `ANSI C`) unless those hardware specs are the actual research subject.
   - Strictly obey **zero one-off acronyms**: mention the specific microcontroller model once when introducing the testbed, then refer cleanly to `ECU` / `processor` and `CAN` / `network`.
   - Focus the prose and figure strictly on the **core control-paper narrative**: (1) real-hardware closed-loop equivalence / feasibility, and (2) modest computational/memory overhead exchanged for substantial performance or communication gains.
4. **Figure Titles, Legends, and Captions**
   - **In-figure subplot titles**: State strictly **what is plotted**—keep them ultra-clean; **avoid `vs.`, `(10-seed bars)`, or embedded percentage conclusions** inside subplot titles.
   - **In-figure legends**: Place shaded-region meanings (e.g., `DoS interval`, `Saturation zone`) directly inside the figure legend rather than bloating captions.
   - **Captions**: Keep captions concise (1–2 lines) yet **independently self-contained** (place relative baselines such as `relative to the passive suspension`, trial counts `10-trial mean ± std`, and clear `(a)...; (b)...` descriptions in the caption).
   - **Terminology & Typography Parity**: Ensure labels inside figures (`trial` vs. `seed`, mechanism acronym, font weights) match the body text 100%.

---

## 4. Conclusion (Final Section)

- Keep to **one concise, restrained paragraph** (~130–160 English words or ~180–260 Chinese characters).
- Mirror the Abstract's scope and claims **without** repeating raw simulation percentages, solver details, or hardware datasheet specs.
- Avoid weakening qualifiers (`Theoretically, ...`).
- Keep **Future Work** broad and strategic (e.g., higher-degree-of-freedom systems, nonlinear uncertainties, more complex network/attack scenarios) rather than tying it rigidly to a narrow hardware setup or one trivial extension.
