#!/usr/bin/env python3
"""Content-conservation audit and three-tier style linter for academic manuscripts.

Supports .tex (file or directory), .md, .txt, and .docx inputs in English or Chinese.

Exit codes:
    0 -> Zero [ERROR] conservation failures (warnings/advisories may still be printed)
    2 -> One or more [ERROR] conservation failures detected

Usage:
    python audit_manuscript.py --after revised.tex [--before original.tex] [--lang en|zh|auto] [--json-out report.json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


# ---------------------------------------------------------------------------
# Text Loading Helpers
# ---------------------------------------------------------------------------

def _read_docx_text(path: Path) -> str:
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    paras = []
    for p in root.findall(".//w:p", ns):
        txt = "".join(t.text for t in p.findall(".//w:t", ns) if t.text).strip()
        if txt:
            paras.append(txt)
    return "\n\n".join(paras)


def _strip_tex_comments(text: str) -> str:
    out_lines = []
    for line in text.splitlines():
        # Strip unescaped % comments
        cleaned = re.sub(r"(?<!\\)%.*$", "", line)
        out_lines.append(cleaned)
    return "\n".join(out_lines)


def _expand_tex_dir_or_file(path: Path) -> str:
    if path.is_dir():
        main_candidates = [path / "main.tex", path / "manuscript.tex", path / "paper.tex"]
        main_tex = next((p for p in main_candidates if p.exists()), None)
        if main_tex is not None:
            return _expand_tex_dir_or_file(main_tex)
        tex_files = sorted(p for p in path.rglob("*.tex") if "archive" not in p.parts)
        return "\n\n".join(_strip_tex_comments(p.read_text(encoding="utf-8", errors="replace")) for p in tex_files)

    raw = _strip_tex_comments(path.read_text(encoding="utf-8", errors="replace"))

    def repl_input(match: re.Match[str]) -> str:
        rel = match.group(1).strip()
        cand = path.parent / (rel if rel.endswith(".tex") else f"{rel}.tex")
        if cand.exists():
            return _expand_tex_dir_or_file(cand)
        return match.group(0)

    return re.sub(r"\\(?:input|include)\{([^}]+)\}", repl_input, raw)


def load_manuscript(path: Path) -> Tuple[str, str]:
    """Return (text, format_kind)."""
    if path.is_dir():
        return _expand_tex_dir_or_file(path), "tex"
    ext = path.suffix.lower()
    if ext == ".tex":
        return _expand_tex_dir_or_file(path), "tex"
    if ext == ".docx":
        return _read_docx_text(path), "docx"
    return path.read_text(encoding="utf-8", errors="replace"), "md" if ext == ".md" else "txt"


def detect_language(text: str) -> str:
    zh_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    en_words = len(re.findall(r"\b[A-Za-z]{2,}\b", text))
    return "zh" if zh_chars > max(80, en_words * 0.4) else "en"


# ---------------------------------------------------------------------------
# Structure & Math Extraction Helpers
# ---------------------------------------------------------------------------

DISPLAY_MATH_RE = re.compile(
    r"\\begin\{(equation\*?|align\*?|flalign\*?|gather\*?|eqnarray\*?)\}(.*?)\\end\{\1\}"
    r"|\\\[(.*?)\\\]"
    r"|\$\$(.*?)\$\$",
    re.DOTALL,
)

INLINE_MATH_RE = re.compile(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", re.DOTALL)


def extract_body_only(text: str, fmt: str) -> str:
    if fmt == "tex":
        m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", text, re.DOTALL)
        if m:
            text = m.group(1)
        # Drop bibliography command tail
        text = re.sub(r"\\bibliography\{[^}]+\}.*$", "", text, flags=re.DOTALL)
    else:
        # Drop trailing References / 参考文献 section for prose scanning
        text = re.split(r"(?im)^\s*(?:#+\s*)?(?:REFERENCES|参考文献)\s*$", text, maxsplit=1)[0]
    return text


def extract_display_equations(text: str) -> List[str]:
    eqs: List[str] = []
    for m in DISPLAY_MATH_RE.finditer(text):
        body = m.group(2) or m.group(3) or m.group(4) or ""
        # Normalize purely layout commands so alignment changes don't trigger false alarms
        norm = re.sub(r"\\label\{[^}]+\}", "", body)
        norm = re.sub(r"\\(?:notag|nonumber|quad|qquad)\b|\\[!;,\\]|&", "", norm)
        norm = re.sub(r"\s+", "", norm)
        if norm:
            eqs.append(norm)
    return eqs


def extract_citations(text: str, fmt: str) -> Set[str]:
    cites: Set[str] = set()
    if fmt == "tex":
        for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text):
            for key in m.group(1).split(","):
                k = key.strip()
                if k:
                    cites.add(k)
    else:
        # Bracketed numeric citations like [1], [14], [15], [1]--[3], [1]-[3]
        for m in re.finditer(r"\[(\d{1,3}(?:\s*[-–—,]\s*\d{1,3})*)\]", text):
            raw = m.group(1)
            for part in re.split(r"\s*,\s*", raw):
                rng = re.match(r"^(\d+)\s*[-–—]+\s*(\d+)$", part)
                if rng:
                    a, b = int(rng.group(1)), int(rng.group(2))
                    if a <= b and (b - a) <= 30:
                        for n in range(a, b + 1):
                            cites.add(str(n))
                elif part.isdigit():
                    cites.add(part)
    return cites


def _replace_display_math(match: re.Match[str]) -> str:
    """Replace display math with '. ' if it ends a sentence, else ' '."""
    body = (match.group(2) or match.group(3) or match.group(4) or "").strip()
    body = re.sub(
        r"(?:\\end\{(?:aligned|cases|array|split|matrix|bmatrix|pmatrix)\}|\\label\{[^}]+\}|\\right\.|\\(?:notag|nonumber|quad|qquad)\b|\\[!;,\\]|\s)+$",
        "",
        body,
    )
    if re.search(r"(?<!\\right)[.。!?！？]$", body):
        return ". "
    return " "


def strip_math_and_commands(text: str, fmt: str) -> str:
    cleaned = DISPLAY_MATH_RE.sub(_replace_display_math, text)
    cleaned = INLINE_MATH_RE.sub(" ", cleaned)
    if fmt == "tex":
        # Remove theorem/lemma/notation headers & non-prose blocks for sentence-length/style scans
        cleaned = re.sub(r"\\(?:label|ref|eqref|cite|includegraphics|bibliographystyle|bibliography|usepackage|documentclass|markboth|thanks|author|vspace|hspace|setlength|setcounter)\b(?:\[[^\]]*\])?(?:\{[^}]*\})*", " ", cleaned)
        cleaned = re.sub(r"\\begin\{(?:tabular|array|table\*?|figure\*?)\}.*?\\end\{(?:tabular|array|table\*?|figure\*?)\}", " ", cleaned, flags=re.DOTALL)
        cleaned = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?", " ", cleaned)
        cleaned = cleaned.replace("{", " ").replace("}", " ")
    else:
        cleaned = re.sub(r"<table>.*?</table>", " ", cleaned, flags=re.DOTALL | re.IGNORECASE)
    return cleaned


def extract_narrative_prose(text: str, fmt: str) -> str:
    """Strip theorem/lemma/notation/proof blocks so sentence-rhythm checks measure narrative prose."""
    if fmt == "tex":
        stripped = re.sub(
            r"\\begin\{(?:theorem|lemma|definition|corollary|assumption|IEEEproof|proof)\}.*?\\end\{(?:theorem|lemma|definition|corollary|assumption|IEEEproof|proof)\}",
            " ",
            text,
            flags=re.DOTALL,
        )
        stripped = re.sub(r"\\emph\{Notation:\}.*?(?:\n\s*\n|$)", " ", stripped, flags=re.DOTALL)
        return strip_math_and_commands(stripped, fmt)
    out = []
    skip = False
    for line in text.splitlines():
        s = line.strip()
        if re.match(r"^(?:Theorem|Lemma|Corollary|Assumption|Proof|Definition|定理|引理|推论|假设|证明|定义)\s*\d*[\.:。．]", s):
            skip = True
        elif re.match(r"^(?:[IVX]+\.|[A-Z]\.|Remark|备注|注|Fig\.|Figure|Table|图|表|\d+\))\s", s):
            skip = False
        if not skip:
            out.append(line)
    return strip_math_and_commands("\n".join(out), fmt)


def extract_quantitative_numbers(text: str, fmt: str) -> Counter[str]:
    """Extract meaningful decimal/percentage/unit numbers from prose (excluding equation/section labels)."""
    prose = strip_math_and_commands(text, fmt)
    # Remove bracketed citations and parenthesized equation numbers like (12)
    prose = re.sub(r"\[\d+(?:\s*[-–—,]\s*\d+)*\]", " ", prose)
    prose = re.sub(r"\(\d{1,3}\)", " ", prose)
    # Capture decimals (e.g., 28.5%, 0.4210, 12.5) and integers with % or units
    pat = re.compile(
        r"(?<![A-Za-z0-9_.])("
        r"\d+\.\d+%?"
        r"|\d+%"
        r"|\d+\s*(?:ms|s|Hz|kHz|MHz|KB|MB|GB|B|N|kg|m/s|dB|kbps|μs|us)\b"
        r")"
    )
    nums: Counter[str] = Counter()
    for m in pat.finditer(prose):
        token = re.sub(r"\s+", " ", m.group(1).strip())
        nums[token] += 1
    return nums


def extract_non_proof_text(text: str, fmt: str) -> str:
    if fmt == "tex":
        return re.sub(r"\\begin\{(?:IEEEproof|proof)\}.*?\\end\{(?:IEEEproof|proof)\}", " ", text, flags=re.DOTALL)
    # Heuristic for Markdown/Word: drop paragraphs beginning with Proof. / 证明
    out = []
    in_proof = False
    for line in text.splitlines():
        s = line.strip()
        if re.match(r"^(?:Proof\.|证明[。.:：])", s):
            in_proof = True
        elif re.match(r"^(?:Theorem|Lemma|Corollary|Remark|Proposition|Section|[IVX]+\.|[A-Z]\.|定理|引理|推论|备注|注)\b", s):
            in_proof = False
        if not in_proof:
            out.append(line)
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Audit Checks
# ---------------------------------------------------------------------------

def run_conservation_audit(before_text: str, before_fmt: str, after_text: str, after_fmt: str) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []

    b_body = extract_body_only(before_text, before_fmt)
    a_body = extract_body_only(after_text, after_fmt)

    # 1. Citations
    b_cites = extract_citations(b_body, before_fmt)
    a_cites = extract_citations(a_body, after_fmt)
    added_cites = sorted(a_cites - b_cites)
    dropped_cites = sorted(b_cites - a_cites)
    if added_cites:
        findings.append({
            "level": "ERROR",
            "category": "conservation.citations",
            "message": f"Newly added citations not present in original: {added_cites}",
        })
    if dropped_cites:
        findings.append({
            "level": "WARN",
            "category": "conservation.citations",
            "message": f"Citations present in original but missing in revised draft: {dropped_cites}",
        })

    # 2. Display equations
    b_eqs = Counter(extract_display_equations(b_body))
    a_eqs = Counter(extract_display_equations(a_body))
    if b_eqs != a_eqs:
        added_eqs = list((a_eqs - b_eqs).elements())
        removed_eqs = list((b_eqs - a_eqs).elements())
        if added_eqs or removed_eqs:
            findings.append({
                "level": "ERROR",
                "category": "conservation.equations",
                "message": (
                    f"Display equations differ from original "
                    f"(+{len(added_eqs)} added/modified, -{len(removed_eqs)} removed/modified). "
                    f"Verify no mathematical expressions were altered."
                ),
                "details": {
                    "added_samples": [e[:80] for e in added_eqs[:3]],
                    "removed_samples": [e[:80] for e in removed_eqs[:3]],
                },
            })

    # 3. Quantitative numbers in prose (flag fabricated additions as ERROR)
    b_nums = extract_quantitative_numbers(b_body, before_fmt)
    a_nums = extract_quantitative_numbers(a_body, after_fmt)
    new_nums = sorted(k for k in a_nums if k not in b_nums)
    dropped_nums = sorted(k for k in b_nums if k not in a_nums)
    if new_nums:
        findings.append({
            "level": "ERROR",
            "category": "conservation.numbers",
            "message": f"New quantitative figures in revised prose not found in original: {new_nums[:15]}",
        })
    if dropped_nums:
        findings.append({
            "level": "ADVISORY",
            "category": "conservation.numbers",
            "message": f"Numbers omitted in revised prose (expected when trimming Abstract/Conclusion or figure-redundant/hardware details): {dropped_nums[:15]}",
        })

    return findings


def run_english_checks(text: str, fmt: str) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    body = extract_body_only(text, fmt)
    prose = strip_math_and_commands(body, fmt)
    non_proof = strip_math_and_commands(extract_non_proof_text(body, fmt), fmt)

    # WARN 1: First-person pronouns
    fp = re.findall(r"\b(we|We|I|our|Our|us|ours|ourselves)\b", prose)
    # Exclude Roman numeral section I.
    fp_clean = [w for w in fp if w != "I"]
    # Check standalone " I " as pronoun (lowercase/sentence-start I followed by verb)
    fp_i = re.findall(r"(?<![A-Z0-9.-])\bI\s+(?:propose|present|study|consider|show|derive|define|introduce|use|obtain|assume|note|have|am|will)\b", prose)
    fp_total = len(fp_clean) + len(fp_i)
    if fp_total > 0:
        findings.append({
            "level": "WARN",
            "category": "style.first_person",
            "message": f"Found {fp_total} first-person pronoun(s): {Counter(fp_clean + fp_i).most_common(6)}",
        })

    # WARN 2: Isolated one-off acronyms (handle plural definitions like ECUs/CANs -> ECU/CAN)
    acronym_defs = re.findall(r"\(([A-Z][A-Za-z0-9-]{1,10})\)", prose)
    one_off = []
    for ac in sorted(set(acronym_defs)):
        base = ac[:-1] if ac.endswith("s") and len(ac) >= 3 and ac[-2].isupper() else ac
        pat_ac = rf"(?<![A-Za-z0-9_])(?:{re.escape(ac)}|{re.escape(base)}s?)(?![A-Za-z0-9_])"
        cnt = len(re.findall(pat_ac, body))
        if cnt <= 1:
            one_off.append(ac)
    if one_off:
        findings.append({
            "level": "WARN",
            "category": "style.one_off_acronyms",
            "message": f"Acronym(s) defined in parentheses but never used again: {one_off}",
        })

    # WARN 3: Parenthetical "[1] and [2]" / "\cite{A} and \cite{B}" without preposition
    if fmt == "tex":
        bad_cite = re.findall(
            r"(?<!\bin\s)(?<!\bof\s)(?<!\bfrom\s)(?<!\bby\s)(?<!\bbetween\s)(?<!\bboth\s)(?<!\band\s)"
            r"\\cite\{[^}]+\}\s+and\s+\\cite\{[^}]+\}",
            body,
        )
    else:
        bad_cite = re.findall(
            r"(?<!\bin\s)(?<!\bof\s)(?<!\bfrom\s)(?<!\bby\s)(?<!\bbetween\s)(?<!\bboth\s)(?<!\band\s)"
            r"\[\d+\]\s+and\s+\[\d+\]",
            body,
        )
    if bad_cite:
        findings.append({
            "level": "WARN",
            "category": "ieee.citation_style",
            "message": f"Possible non-object '[X] and [Y]' citation(s) (IEEE prefers '[X], [Y]' unless governed by a preposition): {bad_cite[:5]}",
        })

    # WARN 4: "vs." / "versus" in captions or figure titles
    if fmt == "tex":
        vs_caps = [m.group(0)[:80] for m in re.finditer(r"\\caption\{[^}]*\b(?:vs\.|versus)\b[^}]*\}", body, re.IGNORECASE)]
    else:
        vs_caps = [m.group(0)[:80] for m in re.finditer(r"(?im)^(?:Fig\.|Figure)\s*\d+[^\n]*\b(?:vs\.|versus)\b", body)]
    if vs_caps:
        findings.append({
            "level": "ADVISORY",
            "category": "figures.caption_vs",
            "message": f"Found 'vs./versus' in figure caption/title (prefer clean 'and' / 'compared with'): {vs_caps[:4]}",
        })

    # WARN 5: Redundant "the" before bare noun + equation/system number
    the_eq = re.findall(
        r"\bthe\s+(?:system|equation|equations|model|formula|criterion|inequality)\s+(?:\\eqref\{[^}]+\}|\(\d+\))",
        body,
        re.IGNORECASE,
    )
    if the_eq:
        findings.append({
            "level": "ADVISORY",
            "category": "grammar.bare_the_ref",
            "message": f"Consider omitting 'the' before bare noun + number: {the_eq[:6]}",
        })

    # ADVISORY 1: Context-sensitive English lexicon reminders
    advisory_patterns = [
        (r"\boutperform(?:s|ed|ing)?\b", "outperform (soften if used in opening or repetitively)"),
        (r"\bunderstate(?:s|d|ing)?\b", "understate (prefer 'may underestimate' to avoid control 'state' root)"),
        (r"\bconversely\b", "conversely (use only for true logical converse; prefer 'Meanwhile,' / 'In contrast,')"),
        (r"\bcompounding\b", "Compounding (prefer 'Beyond' / 'In addition to')"),
        (r"\bfundamental bottleneck\b", "fundamental bottleneck (prefer 'major constraint')"),
        (r"\bwidely studied\b", "widely studied (prefer 'widely adopted' for deployed schemes)"),
        (r"\bwidening its lead\b", "widening its lead (journalistic; prefer 'with improvements over')"),
        (r"\bfair comparison\b", "fair comparison (prefer 'For comparison' / 'under identical conditions')"),
        (r"\bstrictly satisfies\b", "strictly satisfies (prefer 'satisfies')"),
        (r"\bFDI deception\b", "FDI deception (redundant; prefer 'FDI' or 'FDI attacks')"),
        (r"\bbeyond the idealized\b", "beyond the idealized (disparages earlier sections)"),
        (r"\btheoretical criteria\b", "theoretical criteria (prefer 'sufficient criteria')"),
        (r"\balways\b", "always (avoid absolute qualifiers for empirical/adversarial behavior)"),
        (r"\b(?:clip|clipped|clipping|raw)\b", "clip/raw (for actuator saturation prefer 'saturated/unsaturated'; ignore if signal/image processing)"),
        (r"\bswitched\b", "switched (keep only if plant/controller genuinely switches; otherwise use 'piecewise')"),
        (r"\b(?:arise|arises|arising)\s+naturally\b|\bnaturally\s+emerge(?:s|d)?\b", "arise naturally / naturally emerge (prefer concrete engineering verbs like 'are imposed by' or 'follow directly from')"),
        (r"\b(?:LMI|LMIs|LKF|Lyapunov--Krasovskii|H_\\infty|H-infinity)\b", "LMI/LKF/H_inf in non-proof text (keep only if central novelty)"),
    ]
    for pat, label in advisory_patterns:
        target = non_proof if "non-proof" in label else prose
        hits = re.findall(pat, target, re.IGNORECASE)
        if hits:
            findings.append({
                "level": "ADVISORY",
                "category": "lexicon.en",
                "message": f"{label} — {len(hits)} hit(s)",
            })

    # ADVISORY 2: Didactic / prescriptive tone & causal syntax reminders in narrative prose
    narrative = extract_narrative_prose(body, fmt)
    didactic_patterns = [
        (r"\b(?:is|are)\s+therefore\s+(?:important|crucial|essential|necessary)\b", "hollow wrap-up ('is therefore important'); end with concrete technical tension"),
        (r"\bdoes\s+not\s+imply\b", "didactic phrasing ('does not imply'); prefer analytical trade-off phrasing"),
        (r"\b(?:should|must)\s+(?:also\s+)?(?:be\s+)?(?:calibrated|considered|checked|require)\b", "prescriptive tone ('should/must ...'); prefer objective analytical wording unless stating a strict algorithmic condition"),
        (r"(?:^|[.!?]\s+)Because\b", "sentence-initial 'Because' (prefer 'Since', 'As', 'Owing to', or clean direct phrasing)"),
    ]
    for pat, label in didactic_patterns:
        hits = re.findall(pat, narrative, re.IGNORECASE)
        if hits:
            findings.append({
                "level": "ADVISORY",
                "category": "tone.didactic_en",
                "message": f"{label} — {len(hits)} hit(s)",
            })

    # ADVISORY 2b: Percentage vs. percentage-point ambiguity in overhead claims
    pct_delta_hits = re.findall(
        r"\+\s*\d+(?:\.\d+)?\s*(?:\\%|%)\s*\$?\s+(?:computational|CPU|execution|overhead|load)\s*(?:increase|overhead|rise|penalty)?",
        body,
        re.IGNORECASE,
    )
    if pct_delta_hits:
        findings.append({
            "level": "ADVISORY",
            "category": "metrics.pct_vs_pp",
            "message": f"Check whether '+X%' denotes percentage points vs. relative increase (prefer sampling-period headroom framing for tiny CPU shares): {pct_delta_hits[:4]}",
        })

    # ADVISORY 2c: Hardware datasheet trivia leaking into control-paper prose
    hw_hits = re.findall(
        r"\b(?:Flash|SRAM|static\s+RAM|KB|MHz|baud|DWT|WCET|UART|ANSI\s+C)\b",
        prose,
    )
    if hw_hits:
        findings.append({
            "level": "ADVISORY",
            "category": "experimental.hardware_datasheet",
            "message": f"Possible embedded-hardware datasheet detail(s) in prose (keep only if central to the contribution): {Counter(hw_hits).most_common(6)}",
        })

    # ADVISORY 3: Abstract discipline (length & unused acronyms inside Abstract)
    abs_match = None
    if fmt == "tex":
        abs_match = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.DOTALL)
    else:
        abs_match = re.search(r"(?im)^(?:\*\*Abstract\*\*|Abstract)\s*[—:\-]\s*(.+?)(?:\n\s*\n|\n(?:\*\*Index Terms\*\*|Index Terms|Keywords|##?\s*I\.))", body, re.DOTALL)
    if abs_match:
        abs_raw = abs_match.group(1)
        abs_prose = strip_math_and_commands(abs_raw, fmt)
        abs_words = len(re.findall(r"\b[A-Za-z0-9-]+\b", abs_prose))
        if abs_words > 180:
            findings.append({
                "level": "ADVISORY",
                "category": "abstract.length",
                "message": f"Abstract has ~{abs_words} words (typical crisp IEEE target is ~120–160 words); check for flowchart or metric bloat.",
            })

    # ADVISORY 4b: Metric-stuffed single sentences in narrative prose (preserve inline math numbers)
    raw_prose_src = re.sub(r"\\begin\{(?:table\*?|figure\*?|equation\*?|align\*?|flalign\*?|gather\*?)\}.*?\\end\{(?:table\*?|figure\*?|equation\*?|align\*?|flalign\*?|gather\*?)\}", " ", body, flags=re.DOTALL)
    raw_prose_src = re.sub(r"\\(?:ref|eqref|cite|label|subsection|subsubsection|section)\{[^}]*\}", "", raw_prose_src)
    raw_prose_src = re.sub(r"\\(?:text|mathrm|mathbf|mathit)\{([^}]*)\}", r"\1", raw_prose_src)
    raw_sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", raw_prose_src)) if len(s.strip()) > 10]
    metric_dumps = [
        s for s in raw_sents
        if len(re.findall(r"(?<![A-Za-z_])\d+(?:[.,]\d+)+|\b\d+\\,\d+\b|\d+(?:\.\d+)?\\?%", s)) >= 4
        and not re.search(r"parameters?\s+(?:are|is)\s+(?:specified|set|listed|given)", s, re.IGNORECASE)
        and "Table~" not in s
        and "Setting " not in s
    ]
    if metric_dumps:
        findings.append({
            "level": "ADVISORY",
            "category": "rhythm.metric_dump",
            "message": f"{len(metric_dumps)} narrative sentence(s) pack 4+ quantitative metrics; consider keeping only headline takeaways and letting tables/figures carry granular details.",
            "details": {"sample": metric_dumps[0][:140] + "..."},
        })

    # ADVISORY 4: Sentence rhythm on narrative prose (full-body > 45w; Abstract/Intro tighter > 35w & density check)
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", narrative)) if len(s.strip()) > 5]
    long_sents = [s for s in sentences if len(s.split()) > 45]
    if long_sents:
        findings.append({
            "level": "ADVISORY",
            "category": "rhythm.long_sentences",
            "message": f"{len(long_sents)} narrative sentence(s) exceed 45 words; check readability and consider splitting.",
            "details": {"sample": long_sents[0][:140] + "..."},
        })

    # Tighter readability pacing check specifically for Abstract + Section I (Introduction)
    intro_slice = ""
    if fmt == "tex":
        m_abs = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.DOTALL)
        m_int = re.search(r"\\section\{Introduction\}(.*?)(?:\\section\{|\\emph\{Notation:|\Z)", body, re.DOTALL)
        intro_slice = ((m_abs.group(1) if m_abs else "") + "\n" + (m_int.group(1) if m_int else "")).strip()
    else:
        m_sec2 = re.split(r"(?im)^\s*(?:#+\s*)?II\.\s+", body, maxsplit=1)[0]
        # Strip leading title / index terms lines for accurate sentence counts
        m_sec2 = re.sub(r"(?im)^(?:#\s+.*|\*\*Index Terms\*\*.*|Index Terms.*|##?\s*I\.\s*INTRODUCTION)\s*$", "", m_sec2)
        intro_slice = m_sec2.strip()
    if intro_slice:
        intro_prose = strip_math_and_commands(intro_slice, fmt)
        intro_sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", intro_prose)) if len(s.split()) >= 5]
        if intro_sents:
            intro_lens = [len(s.split()) for s in intro_sents]
            over35 = [s for s, w in zip(intro_sents, intro_lens) if w > 35]
            over30_ratio = sum(1 for w in intro_lens if w > 30) / len(intro_lens)
            avg_intro = sum(intro_lens) / len(intro_lens)
            if len(over35) >= 2:
                findings.append({
                    "level": "ADVISORY",
                    "category": "rhythm.intro_long_sentences",
                    "message": f"Abstract/Introduction has {len(over35)} sentence(s) > 35 words (avg {avg_intro:.1f}w); check for overloaded multi-clause sentences.",
                    "details": {"sample": over35[0][:140] + "..."},
                })
            if len(intro_sents) >= 8 and (over30_ratio > 0.30 or avg_intro > 26.0):
                findings.append({
                    "level": "ADVISORY",
                    "category": "rhythm.intro_heavy_pacing",
                    "message": f"Abstract/Introduction pacing is heavy (avg {avg_intro:.1f} words/sentence, {over30_ratio:.0%} > 30 words; aim for balanced 18–25w flow without over-chopping).",
                })

    choppy_runs = 0
    run_len = 0
    for s in sentences:
        wc = len(s.split())
        if 3 <= wc <= 11:
            run_len += 1
            if run_len == 4:
                choppy_runs += 1
        else:
            run_len = 0
    if choppy_runs:
        findings.append({
            "level": "ADVISORY",
            "category": "rhythm.choppy_sentences",
            "message": f"Detected {choppy_runs} stretch(es) of 4+ consecutive very short sentences (<=11 words); consider smoothing transitions.",
        })

    # ADVISORY 3: OCR artifact check for Markdown/text inputs
    if fmt in ("md", "txt"):
        dup_eqs = re.findall(r"(?m)^\(\d{1,3}\)\s*\n+\s*\(\d{1,3}\)$", body)
        broken_hyphs = re.findall(r"\b(?:re-duced|be-ing|con-trol|sys-tem|es-ti-ma|at-tack|per-for-mance|com-mu-ni|sta-bil)\b", body, re.IGNORECASE)
        if dup_eqs or broken_hyphs:
            findings.append({
                "level": "ADVISORY",
                "category": "ocr.artifacts",
                "message": f"Possible OCR artifacts detected (duplicate eq labels: {len(dup_eqs)}, line-break hyphens: {broken_hyphs[:5]}). Flag for author; do not silently rewrite damaged math.",
            })

    return findings


def run_chinese_checks(text: str, fmt: str) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    body = extract_body_only(text, fmt)
    prose = strip_math_and_commands(body, fmt)

    # WARN 1: First-person pronouns
    fp = re.findall(r"(我们|笔者|本人)", prose)
    if fp:
        findings.append({
            "level": "WARN",
            "category": "style.zh_first_person",
            "message": f"发现 {len(fp)} 处中文第一人称代词: {Counter(fp).most_common(5)}",
        })

    # WARN 2: AI hyphen-slogan patterns
    slogans = re.findall(r"“[^”\n]{2,14}[—\-][^”\n]{2,14}”", prose)
    if slogans:
        findings.append({
            "level": "WARN",
            "category": "style.zh_ai_slogan",
            "message": f"发现疑似 AI 腔引号破折号组合表达: {slogans[:5]}",
        })

    # WARN 3: Internal debug / overly exaggerated terms
    warn_terms = [
        ("公平对比", "改用‘在相同条件下对比’或‘对比’"),
        ("严格满足", "改用‘满足’"),
        ("明显优于", "克制表述，改用‘优于’并让数据自证"),
        ("进一步引入", "直接写‘引入’"),
        ("problem=0", "严禁在正文中保留求解器内部状态码"),
        ("标准种子", "删除代码实现术语，改称‘典型单次实现’"),
        ("理论上建立", "删去‘理论上’，直接写‘建立了’"),
    ]
    for term, hint in warn_terms:
        cnt = prose.count(term)
        if cnt:
            findings.append({
                "level": "WARN",
                "category": "lexicon.zh_warn",
                "message": f"'{term}' 出现 {cnt} 次（建议：{hint}）",
            })

    # ADVISORY: Context-sensitive Chinese terms
    adv_terms = [
        ("借鉴", "描述本文核心设计时避免写‘借鉴’"),
        ("认证", "若非密码/身份认证方向，改用‘验证’"),
        ("显著优于", "引言开篇外慎用，优先用具体数据对比"),
        ("精确的", "若非强调数值精度，避免修饰常规保留项"),
        ("解耦", "仅在动力学/变量解耦语境下使用，避免泛化套话"),
        ("大幅", "克制夸张程度副词"),
        ("彻底", "避免绝对化修饰词"),
    ]
    for term, hint in adv_terms:
        cnt = prose.count(term)
        if cnt:
            findings.append({
                "level": "ADVISORY",
                "category": "lexicon.zh_advisory",
                "message": f"'{term}' 出现 {cnt} 次（语境提示：{hint}）",
            })

    # ADVISORY: Chinese didactic / translationese passive reminders
    zh_narrative = extract_narrative_prose(body, fmt)
    zh_didactic = [
        (r"因此[^。]{0,18}(?:十分|非常|尤为)?重要", "避免空洞‘因此……很重要’收尾，改以具体技术矛盾衔接下段"),
        (r"(?:并不意味着|不能仅以[^。]{0,16}认定)", "语气略偏说教，可改用客观权衡分析表述"),
        (r"(?:必须|应当)同时考虑", "非严格数学前提时，建议将指令式‘必须/应当’改为客观分析陈述"),
    ]
    for pat, hint in zh_didactic:
        hits = re.findall(pat, zh_narrative)
        if hits:
            findings.append({
                "level": "ADVISORY",
                "category": "tone.didactic_zh",
                "message": f"中文说教/空泛句提醒 ({len(hits)} 处：{hint})",
            })

    # Check unnatural translated passive ('被') density in Chinese prose
    zh_char_cnt = max(len(re.findall(r"[\u4e00-\u9fff]", zh_narrative)), 1)
    bei_cnt = len(re.findall(r"被[\u4e00-\u9fff]{1,6}", zh_narrative))
    if bei_cnt >= 6 and (bei_cnt / zh_char_cnt) > 0.008:
        findings.append({
            "level": "ADVISORY",
            "category": "style.zh_passive_density",
            "message": f"中文正文出现 {bei_cnt} 处‘被’字句（占比 {bei_cnt/zh_char_cnt:.2%}），请检查是否存在英译中被动语态直译残留。",
        })

    # ADVISORY: Overly long Chinese sentences (> 95 chars)
    zh_sents = [s.strip() for s in re.split(r"[。！？\n]+", prose) if len(re.findall(r"[\u4e00-\u9fff]", s)) > 10]
    long_zh = [s for s in zh_sents if len(s) > 95]
    if long_zh:
        findings.append({
            "level": "ADVISORY",
            "category": "rhythm.zh_long_sentences",
            "message": f"发现 {len(long_zh)} 处超过 95 字的超长中文句，建议检查断句与可读性。",
            "details": {"sample": long_zh[0][:80] + "..."},
        })

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit academic manuscript style and verify content conservation.")
    parser.add_argument("--after", required=True, help="Revised (or single) manuscript path (.tex, dir, .md, .txt, .docx)")
    parser.add_argument("--before", help="Optional original manuscript path for content-conservation comparison")
    parser.add_argument("--lang", choices=["en", "zh", "auto"], default="auto", help="Manuscript language")
    parser.add_argument("--json-out", help="Optional path to save full JSON report")
    args = parser.parse_args()

    after_path = Path(args.after)
    if not after_path.exists():
        print(f"[ERROR] File not found: {after_path}", file=sys.stderr)
        return 1

    after_text, after_fmt = load_manuscript(after_path)
    lang = detect_language(after_text) if args.lang == "auto" else args.lang

    findings: List[Dict[str, Any]] = []

    if args.before:
        before_path = Path(args.before)
        if not before_path.exists():
            print(f"[ERROR] Original file not found: {before_path}", file=sys.stderr)
            return 1
        before_text, before_fmt = load_manuscript(before_path)
        findings.extend(run_conservation_audit(before_text, before_fmt, after_text, after_fmt))

    if lang == "zh":
        findings.extend(run_chinese_checks(after_text, after_fmt))
    else:
        findings.extend(run_english_checks(after_text, after_fmt))

    counts = Counter(f["level"] for f in findings)
    summary = {
        "after": str(after_path),
        "before": str(args.before) if args.before else None,
        "language": lang,
        "format": after_fmt,
        "counts": {
            "ERROR": counts.get("ERROR", 0),
            "WARN": counts.get("WARN", 0),
            "ADVISORY": counts.get("ADVISORY", 0),
        },
        "findings": findings,
    }

    print(f"=== Manuscript Audit ({lang.upper()} / {after_fmt}) ===")
    print(f"ERROR: {summary['counts']['ERROR']} | WARN: {summary['counts']['WARN']} | ADVISORY: {summary['counts']['ADVISORY']}")
    for f in findings:
        print(f"[{f['level']}] ({f['category']}) {f['message']}")

    if args.json_out:
        out_path = Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    return 2 if summary["counts"]["ERROR"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
