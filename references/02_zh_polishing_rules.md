# Chinese Academic Polishing & Logic Iteration Guide

Use this reference for **Path ZH** (Chinese manuscript polishing) and the Chinese logic-iteration phase of **Path ZH→EN**. The goal is crisp, restrained, technically precise engineering-journal Chinese that accelerates structural decision-making before (or alongside) English drafting.

---

## 1. Why Chinese Iteration Comes First

In technical writing, iterating on a Chinese draft excels at **macro-logic decisions**:
- Exposing hollow opening paragraphs and disconnected literature reviews;
- Detecting fake causality (“因此”前后并无因果推演);
- Eliminating redundant contributions, weak ablations, and repetitive phrasing;
- Calibrating the abstraction level of Abstract, Remarks, Proofs, and Conclusion.

Keep Chinese polishing focused on **clarity, logic density, and academic restraint**—not flowery prose.

---

## 2. Hard & Default Chinese Style Rules

### 2.1 Objective Perspective & Natural Chinese Voice (Tier 2 Default)
- Eliminate first-person pronouns (“我们”“笔者”“本人”), replacing with “本文” (sparingly) or natural active/subjectless academic constructions (“建立了……”“给出了……”“对比表明……”)。
- **尊重中英文语态差异（忌翻译腔“被”字泛滥）**：英文论文对无生命技术主语普遍偏好被动语态，但**中文学术书面语天然偏好无主句与简洁主动句**（如“传感器周期采样系统状态”“可有效抑制冗余传输”），切忌为了对齐英文而强行堆砌“被传感器采样”“被有效抑制”等生硬“被”字句。
- **同行平视视角（去科普说教）**：删去面向同行显得多余的教材式定义句（如单独成句解释“控制器根据反馈算控制量、执行器再驱动对象”）以及“因此……十分重要”“必须同时考虑……”等空洞说教/指令式口吻，改用聚焦机理与权衡的客观分析陈述。
- **“事件 → 后果”因果闭环**：中文润色时重点检查每一段综述末尾是否交代了“现有做法留下了什么局限/会带来什么性能后果”，以及贡献条目是否写成了算法步骤流水账而非“核心设计 + 解决的痛点/带来的收益”。

### 2.2 Eliminate AI-Style Clichés & Hyphenated Slogans (Tier 1/2)
Avoid theatrical, marketing, or AI-generated phrasing:
- **Hyphenated / Quoted Slogan Combos**: 如“短时阻塞—休眠蓄能”“网-物协同”“以攻代守”“逻辑闭环”“全景对照” → 改用平实机理描述（如“非周期有限能量干扰区间”“间歇性阻塞与数据篡改”）。
- **Self-Inflating / Exaggerated Modifiers**: 谨慎清除“精确的（用于常规保留项）”“显著/明显优于”“大幅领先”“全面领先”“彻底摆脱/扭转”“强抗退化韧性”“极易部署”“严格满足假设 1”“公平对比” → 改为克制、数据自证的表述（“保留了……”“优于”“相比……降低了 X%”“满足假设 1”“在相同条件下对比”）。
  - *Exception*: 引言开篇在描述公认领域共识时（如“相较传统方法具有明显优势”），可视语境适度保留“明显/显著”，避免全文机械清零导致语句过淡。
- **Verbose Transition Fillers**: 删去无信息量的“进一步引入”“进一步地”“值得注意的是（高频滥用时）”“毋庸置疑”“不难看出” → 直接陈述数学或实验操作（“引入……”“由式 (x) 可得……”）。

### 2.3 Control-Theory & Engineering Precision (Tier 2/3 Context-Sensitive)
- **避免混淆信息安全词汇**：“认证 / 证书”（易与密码学身份认证混淆）→ 在稳定性/控制器检验语境下优先改为“验证”“验证可行性”“分析判据”（若论文主题本身属于安全认证方向，则保留“认证”）。
- **避免贬低自身创新**：描述本文设计机制时避免使用“借鉴了……的思路” → 直接陈述“设计了……”“采用了……”。
- **避免弱化理论成果的修饰**：结论或摘要中避免写“理论上建立了充分条件” → 直接写“建立了……充分条件”。
- **克制使用“耦合/解耦”套话**：仅在确实描述物理变量耦合或动力学解耦时使用；在实验对比或机制区分场景下，用“为考察……机制本身的作用”“不再依赖于……”替代泛化的“解耦”。
- **不过度重复单一背景定语**：若某物理实现细节（如“电液”“四旋翼特定型号”）仅用于解释某个具体约束的物理成因，在引言对应处交代一次即可，摘要、建模正文与结论中不必逢句必带。
- **隐藏内部开发与调参痕迹**：
  - 绝不在备注（Remark）中与自己此前废弃的内部方案对比，改与主流已发表文献的常见假设对比；
  - 绝不在正文出现“标准种子 (2026xxxx)”“`problem=0`”“代码采用四阶龙格-库塔 5000 步”等实现流水账，改写为“典型单次实现与 $N$ 组独立随机仿真（均值 $\pm$ 标准差）”“仿真时长为 $10\text{ s}$”；
  - 绝不写刻意显摆调参结果的排序口号（如“结果呈现出物理一致的单调退化排序：标称 > 单一攻击 > 混合攻击 > 被动”），让图表和客观数据自然呈现。

---

## 3. Section-Level Chinese Craftsmanship

- **摘要**：压缩至 200–280 字左右，按“研究问题 → 现有不足 → 本文方法与高层效果 → 理论条件 → 仿真/实验验证”收束，不逐条复述算法分支流程，不堆具体仿真百分比。
- **引言**：
  - 每段段首紧扣上段段尾留出的问题，避免“段与段各自独立”；
  - 攻击或扰动综述按“先点明威胁类别 → 分别阐明作用机理 → 引出实际约束（如能量有限/隐蔽性）→ 指出已有研究不足”的顺滑逻辑展开；
  - 贡献前导段 1–2 句点明本文研究对象与整体框架，随后以 `1)`、`2)`、`3)` 分点列出高内聚贡献，不与前导段重复。
- **建模与定理证明**：
  - 删去“为转化为连续/离散分析框架”“采用经典输入时滞法”等教科书式套话，直接陈述数学操作与推导；
  - 定理声明按“考虑系统…… → 给定参数…… → 若存在矩阵/标量……满足不等式…… → 则系统……”分层，消除超长倒装句；
  - 证明开篇直接“构造……”，矩阵子块说明直接“其中……”，放缩过程书面严谨，禁用“技巧处理”“展开即得”等口语化表达。
- **仿真与图表叙述**：
  - 表格结果讨论避免“仅 1–2 句干巴指代”或“其一、其二、其三、其四的长篇分点流水账”，改写为 **1 个逻辑连贯、突出核心定量结论的紧凑自然段**；
  - 图题控制在 1–2 行，阴影区或辅助说明放进图内图例而非堆入图题。
- **结论**：
  - 1 段紧凑收束（约 180–260 字），不重复仿真数据，未来展望保持宏观视野（如拓展至更复杂系统维度、不确定性或复合网络场景），不强绑具体硬件型号或狭窄实现细节。

---

## 4. Preparing a Chinese Draft for English Conversion (`Path ZH→EN`)

When a Chinese draft finishes logic iteration and is ready to move to English, perform a quick **pre-translation normalization check**:
1. Confirm every paragraph has one clear topic sentence and explicit transition.
2. Confirm all symbols, acronyms, and theorem/remark numbers are finalized.
3. Mark any domain-specific terms whose standard English equivalents must remain fixed throughout the manuscript (e.g., plant state variables, disturbance names, performance indices, and stability definitions).
4. Proceed directly to [03_en_style_and_lexicon.md](./references/03_en_style_and_lexicon.md) to rewrite into calibrated IEEE English rather than translating sentence-by-sentence.
