# De-Identified Before/After Polishing Examples

These anonymized, synthetic examples illustrate the exact target register, structural pacing, and restraint expected across both English and Chinese manuscripts. Use them as stylistic anchors—**never** copy domain-specific terms into unrelated papers.

---

## Example 1: Abstract Compression & Elevation (English)

### Before (Verbose, Low-Level, Number-Heavy)
> Sparse or corrupted state updates can degrade networked feedback, while asymmetric input limits restrict the corrective effort. This paper develops a saturation-aware event-triggered controller for a networked mechanical system under denial-of-service (DoS), false-data-injection (FDI), transmission delay, and asymmetric limits. On the sensor side, a directional saturation-aware weighted trigger schedules transmissions using same-sign saturation pressure, clipped-force variation, and weighted state energy, paired with a quiet-refresh rule. A fixed-window Lyapunov--Krasovskii functional combined with a dead-zone sector condition establishes an LMI criterion for stability and $H_\infty$ disturbance attenuation. Simulations show that the proposed design reduces the RMS output by 35.4% and 33.8% relative to the open-loop baseline in nominal and hybrid scenarios, respectively, using only 48 packets over 10 s, outperforming the reference controller by 12.6%.

### After (Crisp 5-Sentence IEEE Abstract, ~125 Words)
> This paper addresses resilient event-triggered control for networked control systems subject to hybrid cyberattacks and asymmetric actuator saturation. However, actuator saturation is often overlooked in existing event-triggered schemes, which may lead to redundant transmissions during saturation and slow transient recovery under attacks. To address this issue, a bounded saturation-aware adaptive event-triggered scheme is developed at the sensor side to suppress redundant packets during saturation while accelerating updates upon force reversal. Furthermore, under aperiodic finite-energy denial-of-service (DoS) jamming, stochastic Bernoulli false data injection (FDI) attacks, and transmission delay, sufficient criteria for local mean-square asymptotic stability, disturbance attenuation, and controller--trigger co-design are established. Finally, comparative simulations and processor-in-the-loop (PIL) tests are conducted to verify the feasibility and superiority of the proposed strategy.

**Why it improved**: Removes raw simulation percentages, internal sub-variable lists, minor fallback rules, and routine LMI/LKF/$H_\infty$ labels; softens the gap sentence (`However, ... is often overlooked`); maintains strict 5-move flow without adding a single new technical claim.

---

## Example 2: Introduction Opening & Inter-Paragraph Cohesion (English)

### Before (Abrupt Opening + Choppy/Over-Nested Translationese)
> Active control systems outperform passive designs in vibration attenuation and stability, and have therefore attracted sustained attention [1] and [2]. Networked links simplify wiring layouts, while operating over shared buses exposes the loop to limited bandwidth and attacks [3], [4]. A fundamental bottleneck is bandwidth. Periodic sampling causes congestion [5]. Event-triggered mechanisms (ETMs) are widely studied and transmit when an error condition is violated [6]. Despite the resource-saving benefits of ETMs, open links connecting control with telematics expose loops to DoS and FDI deception [7]. DoS attacks block packets [8]; conversely, FDI attacks stealthily tamper with delivered state payloads [9]. Compounding these threats, neglecting asymmetric saturation understates discomfort and degrades performance [10].

### After (Natural Framing + Smooth Causal Chain + Passive/Modal Calibration)
> In recent years, active control systems have attracted growing attention in modern engineering applications [1], [2]. Compared with conventional passive assemblies, they can provide clear advantages in disturbance attenuation and dynamic stability. Increasingly, sensors, controllers, and actuators are connected via shared communication networks [3], [4]. Although networked architectures can simplify wiring layouts, finite bandwidth, transmission delay, and cyber threats are inevitably introduced when feedback loops are closed over shared open networks.
>
> Limited bandwidth on shared buses is a major constraint in networked loops. Conventional time-triggered schedules release measurements periodically, which may cause redundant traffic and congestion [5]. To reduce redundant transmissions, event-triggered mechanisms (ETMs) have been widely adopted, transmitting sampled data only when a prescribed error threshold is exceeded [6].
>
> Although communication resources can be saved effectively by ETMs, loops over open networks remain exposed to malicious cyberattacks, primarily DoS jamming and FDI attacks [7]. Specifically, DoS attacks can block communication channels and cause packet dropouts [8], whereas state-dependent false signals can be injected by FDI attacks into transmitted packets to degrade closed-loop performance [9].
>
> Beyond network-side threats, practical actuators are also subject to asymmetric saturation [10]. Neglecting such saturation may underestimate transient degradation and can destabilize the closed loop.

**Why it improved**: Replaces abrupt `outperform` opener with natural `In recent years, ...`; fixes parenthetical `[1] and [2]` → `[1], [2]`; replaces `fundamental bottleneck`, `widely studied`, `violated`, `FDI deception`, `conversely`, `stealthily tamper with delivered state payloads`, `Compounding`, `understates`; adds modal moderation (`can`/`may`) and clean inter-paragraph links (`Although...`, `Beyond...`).

---

## Example 3: Introduction Lead-In vs. Contribution Separation (English)

### Before (Lead-In Repeats Contribution Details)
> To address these issues, this paper develops a resilient framework using a bounded adaptive trigger based on indicators $p_k$, $d_k$, and $\Delta E_k$ with a refresh rule, and constructs a switched time-delay model to obtain stability and co-design criteria. The main contributions are summarized as follows:
> 1) A unified switched model is formulated integrating delay, attacks, and saturation.
> 2) A bounded adaptive trigger using $p_k$, $d_k$, and $\Delta E_k$ with a refresh rule is designed.
> 3) A less conservative LMI design method is proposed and verified by simulations.

### After (Layered 2-Sentence Bridge + Cohesive Non-Redundant Contributions)
> Motivated by these issues, this paper investigates resilient event-triggered control for networked systems under energy-constrained hybrid attacks, transmission delay, and asymmetric actuator saturation. By integrating saturation-aware triggering with stochastic time-delay analysis, a unified resilient control framework is established. The main contributions of this paper are summarized as follows:
> 1) A bounded saturation-aware adaptive event-triggered scheme is designed for asymmetrically saturated networked loops under hybrid attacks. By responding directionally to saturation and force reversals within a prescribed threshold interval, redundant transmissions during saturation can be suppressed and transient recovery can be accelerated.
> 2) A closed-loop stochastic time-delay model is formulated to integrate direct feedthrough, receiver holding, aperiodic finite-energy DoS jamming, Bernoulli nonlinear FDI, and asymmetric saturation. Based on this model, sufficient criteria for local mean-square asymptotic stability, $\mathcal{L}_2$ disturbance attenuation, and controller--trigger co-design are established and validated through comparative simulations and embedded tests.

**Why it improved**: Eliminates repetition between lead-in and bullets; removes unverified minor sub-rule from headline claims; drops misleading `switched` label and weak standalone modeling/conservatism bullets.

---

## Example 4: Simulation Table Discussion — The Goldilocks Calibration (English)

### Before A (Too Dry)
> Table I summarizes the closed-loop metrics across all five scenarios. The proposed controller achieves better performance than the passive and reference designs.

### Before B (Too Long & Bullet-Heavy)
> Table I summarizes the quantitative metrics across five operating modes, revealing four main findings. First, in nominal mode, the RMS output drops from 0.720 to 0.482 (33.06%), whereas the reference drops to 0.518 (28.05%). Second, in FDI-only mode, ... Third, in DoS-only mode, ... Fourth, in hybrid mode, the metrics show a physically consistent monotonic degradation ordering: Nominal > FDI-only > DoS-only > Hybrid > Passive, strictly satisfying all constraints under a fair comparison.

### After (Cohesive ~8–10 Line Quantitative Paragraph)
> The closed-loop metrics across all five operating modes are summarized in Table I. Under all active scenarios, the highest RMS output reduction is achieved by the proposed strategy (29.8%–33.1%, and 30.4% ± 0.3% over 10 hybrid trials), with improvements over [12] of 8.1 percentage points in DoS-only and 7.4 percentage points in 10-trial hybrid operation. From nominal to hybrid mode, its attenuation is reduced by only 2.7 percentage points compared with 6.0 percentage points for [12], confirming stronger resilience. Meanwhile, peak responses remain below the open-loop baseline, all safety bounds are satisfied, and communication stays nearly constant at 68–70 packets, avoiding the attack-induced traffic surge of [12] (84–92 packets).

**Why it improved**: Concise, flowing single paragraph; extracts high-level comparative insights without reciting every cell or telegraphing hand-tuned monotonic orderings.

---

## Example 5: Hardware / PIL Validation — Anti-Datasheet Calibration (English)

### Before (Hardware Engineering Report Tone + One-Off Acronyms)
> To further verify practical deployability beyond the idealized model in Sections IV-A–IV-C, a processor-in-the-loop (PIL) testbed is built using a high-fidelity physical plant coupled with a 500 kbps CAN 2.0B bus (16-bit quantized 8-byte frames) and a 100 MHz 32-bit microcontroller (MCU) running auto-generated ANSI C code over USB-UART with hardware floating-point unit (FPU) and DWT cycle counter measuring worst-case execution time (WCET). Because the rational law avoids transcendental math, the MCU achieves 11.4 μs average time and 12.8 μs WCET using 3.1 KB Flash and 112 B RAM...

### After (Concise IEEE Control-Paper Tone, Zero One-Off Acronyms)
> To further validate the effectiveness and real-time feasibility of the proposed strategy, a processor-in-the-loop (PIL) test bench is established, as shown in Fig. 8(a). In this setup, the physical plant and CAN channel are modeled in simulation, where the asymmetric actuator limits arise naturally from the physical dynamics, while the proposed algorithm is deployed on an embedded ECU to close the loop. Under the hybrid-attack scenario in Fig. 8(b), the closed-loop PIL trajectory matches the pure simulation benchmark across all 2,001 sampling steps with zero triggering mismatches while satisfying all safety bounds. Moreover, as compared in Figs. 8(c)–(d), with compact memory usage (3.1 KB Flash and 112 B static RAM), the proposed scheme requires an average execution time of 11.4 μs per step (0.57% of the 2 ms sampling period), representing only a +0.28% computational increase over the conventional adaptive scheme while reducing 5-trial mean total CAN frames by 38.5%.

**Why it improved**: Eliminates self-deprecating `beyond the idealized model`, removes datasheet clutter (`500 kbps`, `16-bit`, `168 MHz`, `Embedded Coder`, `ANSI C`, `USB-UART`), eliminates all one-off acronyms (`FPU`, `DWT`, `WCET`, `MCU`), and focuses tightly on equivalence and compute-vs-traffic trade-off.

---

## Example 6: Chinese Academic Restraint & Anti-AI Calibration (Chinese)

### Before (AI Cliché + Exaggerated Modifiers + Internal Artifacts)
> 针对“短时阻塞—休眠蓄能”混合攻击，本文借鉴文献思路进一步引入了精确的直接馈通项，并在注 2 中与此前废弃的定长超龄方案进行对比，验证了我们的方案在公平对比下显著优于传统方法，严格满足假设 1，且通过 YALMIP/SeDuMi（`problem=0`）完成了认证。从理论上建立了充分条件，未来将拓展至基于某型号单片机的硬件在环实验。

### After (Restrained, Objective Engineering Chinese)
> 针对非周期有限能量混合攻击，本文在闭环模型中保留了直接馈通项，并在注 2 中与现有周期性阻塞模型进行对比分析。在相同工况下，所提策略在控制性能与通信效率方面优于对比方案，且满足假设 1 的约束条件，并通过数值求解验证了所设计参数的可行性。本文建立了闭环稳定性与干扰抑制充分条件；未来工作将聚焦于将所提框架拓展至含非线性不确定性与更复杂网络攻击场景的高维系统。

**Why it improved**: Removes AI hyphen-slogan (`短时阻塞—休眠蓄能`), first-person (`我们`), exaggerated modifiers (`精确的`、`公平对比`、`显著优于`、`严格满足`、`进一步引入`), `借鉴`/`认证`/`理论上`, internal abandoned baseline & solver log (`problem=0`), and overly narrow hardware future work.
