# paper-polishing

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-4f46e5)](./SKILL.md)
[![领域](https://img.shields.io/badge/领域-控制理论%20%7C%20NCS%20%7C%20MAS%20%7C%20CPS-0ea5e9)](#适用范围)
[![语言](https://img.shields.io/badge/双语-中文%20%26%20English-10b981)](#语言路径与模式)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](./LICENSE)

面向控制理论、网络化控制系统（NCS）、多智能体系统（MAS）、信息物理系统（CPS）、状态估计及相关工程理论方向论文的开源 AI Agent Skill，专注于**逻辑重构、中英文双语学术润色与多轮批注迭代修订**。

> **核心承诺**：在不新增任何研究结论、数学假设、引用文献或实验数据的前提下，重组逻辑主线、消除翻译腔与说教感，并将全文对齐到成熟的 IEEE 学术表达水准。

---

## 适用范围与解决的问题

通用大模型润色提示词在工程理论论文上经常出现四类问题：

| 常见问题 | `paper-polishing` 的解决方式 |
|---|---|
| **摘要/引言空泛或头尾脱节**：开头与后文建模/实验对不上，综述像流水账且没有推导出真正的研究缺口 | **强制通读全文 + 头尾逻辑审计**：先建立 Fact-Lock 事实清单与覆盖检查，要求每段收束于有原文依据的 *Fact → Consequence* 因果链，发现缺口只报告、不编造 |
| **中译英“直译鸿沟”**：中文逻辑顺了，但直译成英文后出现长难句堆砌、僵硬措辞和 IEEE 格式偏差 | **两阶段双语工作流（`ZH → EN`）**：把“中文快速定逻辑”与“英文学术语域校准”解耦，兼顾英文被动/情态平衡与中文自然主动/无主句表达 |
| **说教语气、数据手册化与指标混淆**：出现教科书科普句、指令式 `should/must`、PIL/HIL 写成单片机数据手册、单句硬塞过多图内已标数字、把“百分点”误写成相对 `%` 增幅 | **同行语域 + 中间章节规范**：去除冗余硬件细节与图内重复数字，以控制周期裕度表述极小计算开销，区分百分点（percentage points）与相对增长率 |
| **大模型悄悄编造或漏改数据**：篡改定理前提、丢失引用、改错方程或凭空补造解释 | **三层治理 + 自动守恒审计（`scripts/audit_manuscript.py`）**：交付前自动核验公式、引用与定量数值守恒，并分级提示风格与表述问题 |

---

## 快速安装（最快的方法是直接把链接丢给agent让agent自己来）

`paper-polishing` 遵循通用 `SKILL.md` 规范，兼容 **Antigravity**、**Claude Code**、**Cursor**、**Codex** 等支持 `SKILL.md` 的 Agent 工具。

### 方式一：通过 `skills` CLI 安装（如已安装）

```bash
npx skills add mortalnb/paper-polishing
```

### 方式二：项目级安装（推荐用于论文仓库）

直接克隆到论文仓库的 skill 目录中，Agent 会自动发现：

```bash
# Antigravity / 通用 .agents 约定
git clone https://github.com/mortalnb/paper-polishing.git .agents/skills/paper-polishing

# Claude Code 约定（可选）
git clone https://github.com/mortalnb/paper-polishing.git .claude/skills/paper-polishing
```

### 方式三：全局安装

```bash
# Antigravity 全局目录
git clone https://github.com/mortalnb/paper-polishing.git ~/.gemini/config/skills/paper-polishing

# Claude Code 全局目录
git clone https://github.com/mortalnb/paper-polishing.git ~/.claude/skills/paper-polishing
```

### Python 辅助脚本依赖

核心审计脚本 `audit_manuscript.py`、Word `.docx` 解析及 LaTeX 修订色清理脚本 `toggle_review_colors.py` **仅依赖 Python 3 标准库**。如需提取 PDF 批注（`extract_annotations.py`），安装以下任一 PDF 后端即可：

```bash
pip install pymupdf   # 推荐（可精确提取高亮文本与批注）
# 或: pip install pypdf
```

---

## 工作流概览

```mermaid
flowchart LR
    A["输入手稿<br/>(.tex / .docx / OCR .md / 纯文本)"] --> B["Step 1: 通读全文<br/>与事实锁定清单"]
    B --> C["Step 2: 头尾逻辑<br/>与覆盖度诊断"]
    C --> D["Step 3: 分层改写<br/>(ZH / EN / ZH→EN)"]
    D --> E["Step 4: audit_manuscript.py<br/>守恒与风格体检"]
    E --> F["Step 5: 润色稿<br/>与诊断备忘录"]
    F --> G["作者 PDF / Word<br/>审阅批注"]
    G --> H["extract_annotations.py<br/>局部/全局分类与辩证评估"]
    H --> I["LaTeX 三色修订<br/>(蓝 / 红 / 黑)"]
    I --> J["toggle_review_colors.py<br/>一键清色定稿"]
```

---

## 语言路径与模式

### 润色模式

- **Mode 1 — 摘要与引言深度重构**：通读全文完成头尾一致性审计后，集中重构并润色 Abstract、Keywords 与 Section I（默认保留原标题，仅在报告中给出可选改进建议）。
- **Mode 2 — 全篇逻辑与风格对齐（默认）**：在 Mode 1 基础上覆盖建模、定理与证明（完整保留实质推导步骤）、Remark、仿真/实验分析、PIL/HIL 叙述、图表标题与结论，并执行全文跨章节一致性检查（方法命名、缩写生命周期、假设–验证对应关系与符号检查）。同时避免机械润色：按需精简图内已有数值与硬件数据手册细节，核验百分点与相对增幅表述。

### 语言路径

| 路径 | 适用场景 | 重点 |
|---|---|---|
| **Path ZH** | 中文初稿与早期结构快速迭代 | 快速梳理逻辑主线，清除 AI 套话与超长从句，保留自然的主动/无主句学术中文 |
| **Path EN** | 投向 IEEE Transactions / Automatica / SCI 期刊的英文稿 | 逻辑审计 + 同行级 IEEE 语域、被动引介机制、情态克制、长短句节奏与引用/缩写规范 |
| **Path ZH→EN** | 先用中文锁逻辑、再写英文 | 先在中文阶段迭代至逻辑定稿，再直接跨过“直译鸿沟”输出地道英文 |

### 支持的输入格式

- **LaTeX 工程（`.tex` 单文件或目录）**：完整保留宏定义、`\label`/`\ref`/`\eqref`、`\cite` 键与数学环境；支持可选三色审阅标记（`\revmod` 蓝 / `\revkeep` 红）与一键清色。
- **Word 文档（`.docx`）**：原生解析正文与批注，无需额外插件。
- **OCR 导出 Markdown（`.md`）与纯文本**：自动将疑似 OCR 缺陷（页眉页脚残留、重复公式号、断行连字符、符号乱码）单独列入核查清单，**绝不擅自猜测或改写受损公式**。

---

## 常用提示词示例（直接复制使用）

### 1. 摘要与引言深度润色（Mode 1，英文）
> 请使用 `paper-polishing` skill，按 **Mode 1（Path EN）** 处理 `manuscript/`。先诊断摘要/引言与后文的一致性，在不新增任何科研内容的前提下重构并润色 Abstract 和 Section I，运行守恒审计脚本，并列出需要我决策的结构缺口。

### 2. 全文逻辑与风格对齐（Mode 2，默认）
> 请使用 `paper-polishing`（**Mode 2**，**Path EN**）对齐 `manuscript/` 中的全文（Abstract 至 Conclusion）。严格保持公式、引用与核心数值守恒，并给出简洁的修改诊断报告。

### 3. 中文定逻辑 → 地道 IEEE 英文（`Path ZH → EN`）
> 先用 `paper-polishing` 的 **Path ZH** 重构并润色中文草稿 `draft_zh.md` 的逻辑结构，等我确认中文逻辑后再转换为地道 IEEE 风格英文。

### 4. 处理 OCR 导出的论文（无 LaTeX 源码）
> 请使用 `paper-polishing`（**Mode 1**）处理 `paper_ocr.md`。先通读全文锁定事实，润色摘要与引言，把 OCR 疑似缺陷单独列清单，不要改动任何公式。

### 5. 多轮 PDF / Word 批注修订
> 我在 `draft_annotated.pdf`（或 `draft_annotated.docx`）中加了批注。请用 `paper-polishing` 提取全部批注，区分局部意见与全局规范并辩证评估每条意见后再修改；采纳修改标蓝，保留并说明理由处标红。

### 6. 定稿清色
> 这一轮审阅没问题了，请用 `paper-polishing` 移除所有修订颜色宏，并跑一次最终守恒与风格审计。

---

## 三层治理原则（防止过度拟合）

1. **Tier 1 — 硬约束（绝不违反）**：零新增科研结论/假设/引用/数据；明确区分“基于原文的逻辑显化”与“编造”；有缺口只标注不代补；防止综述中把本文创新错归给文献；保持概念诚实与术语一致。
2. **Tier 2 — 推荐默认（按子领域与语言适配）**：简洁高层的 4–6 句摘要（英文 ~120–160 词 / 中文 ~200–280 字）、漏斗式引言与均衡句长节奏（不机械切碎）、去说教同行语域、结果导向贡献条、~8–12 行紧凑实验分析段、图内已有数字不重复堆砌、去硬件数据手册化、百分点与相对增幅精准区分、克制收尾的结论。
3. **Tier 3 — 语境敏感提醒（先看子领域）**：对 `switched`、`clip/raw`、`burst`、`arise naturally`、非证明段中的 `LMI/LKF`、动词 `state` 等词先判断是否属于该子领域标准术语，再决定是否替换。

---

## 辅助脚本命令行参考

所有脚本位于 [`scripts/`](./scripts/) 下，可由 Agent 自动调用，也可在终端手动运行：

```bash
# 1. 提取带批注 PDF 或 Word (.docx) 中的高亮与批注
python scripts/extract_annotations.py path/to/annotated.pdf --out annotations.json
python scripts/extract_annotations.py path/to/annotated.docx --out annotations.json

# 2. 对比改前/改后，校验内容守恒并运行三层风格检查
#    退出码 0 = 零 [ERROR] 守恒错误；退出码 2 = 检测到守恒错误
python scripts/audit_manuscript.py --before orig.tex --after revised.tex --lang en
python scripts/audit_manuscript.py --before orig_zh.md --after revised_zh.md --lang zh

# 3. 单文件预检查（自动识别语言）
python scripts/audit_manuscript.py --after draft.md --lang auto --json-out audit.json

# 4. 注入或一键剥离 LaTeX 三色修订宏（\revmod 蓝，\revkeep 红）
python scripts/toggle_review_colors.py --init-macros path/to/main.tex
python scripts/toggle_review_colors.py --strip path/to/manuscript/ --dry-run
python scripts/toggle_review_colors.py --strip path/to/manuscript/
```

---

## 仓库结构

```text
paper-polishing/
├── SKILL.md                             # 主工作流、三层治理规则与多轮批注闭环
├── README.md                            # 中文说明、安装指南与常用提示词
├── LICENSE                              # MIT 许可证
├── .gitignore
├── references/
│   ├── 01_intro_and_full_logic.md       # 头尾逻辑审计矩阵与章节结构蓝图
│   ├── 02_zh_polishing_rules.md         # 中文逻辑迭代与学术写作规范
│   ├── 03_en_style_and_lexicon.md       # 英文语域、去说教、百分点精度与 IEEE 规范
│   ├── 04_middle_sections_rules.md      # 建模、定理/证明、仿真/PIL、图题与结论规范
│   └── 05_before_after_examples.md      # 脱敏前后对照校准示例
└── scripts/
    ├── extract_annotations.py           # PDF (PyMuPDF/pypdf) 与 DOCX 批注提取器
    ├── audit_manuscript.py              # 守恒校验 + 双语风格/节奏/硬件细节/指标密度检查
    └── toggle_review_colors.py          # 花括号安全的 LaTeX 修订色注入与清理器
```

---

## 针对特定期刊或课题组的定制

`references/` 下采用模块化拆分，无需重写 `SKILL.md` 即可按需调整：

- **目标期刊要求摘要写定量数字** → 放宽 `references/01_intro_and_full_logic.md` 中的相关默认项。
- **目标期刊偏好主动 `we`** → 调整 `references/03_en_style_and_lexicon.md` 的语态默认项。
- **课题组固定术语表** → 在 `references/02_zh_polishing_rules.md` 或 `references/03_en_style_and_lexicon.md` 追加映射即可。

---

## 开源协议

基于 [MIT License](./LICENSE) 发布。
