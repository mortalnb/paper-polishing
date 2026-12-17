#!/usr/bin/env python3
"""Extract review annotations (highlights + comments) from PDF or Word (.docx) files.

Usage:
    python extract_annotations.py <annotated.pdf|annotated.docx> [--out annotations.json]
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, List


def _extract_pdf_fitz(pdf_path: Path) -> List[Dict[str, Any]]:
    import fitz  # type: ignore

    doc = fitz.open(str(pdf_path))
    items: List[Dict[str, Any]] = []
    idx = 0

    for page_no in range(len(doc)):
        page = doc[page_no]
        words = page.get_text("words")  # (x0, y0, x1, y1, word, block, line, word_no)
        annots = list(page.annots() or [])
        # Sort top-to-bottom, left-to-right (accounting for two-column layouts roughly by column)
        page_w = page.rect.width

        def sort_key(a: Any) -> tuple:
            r = a.rect
            col = 0 if (r.x0 + r.x1) / 2.0 < page_w * 0.52 else 1
            return (col, round(r.y0, 1), round(r.x0, 1))

        annots.sort(key=sort_key)

        for annot in annots:
            atype = annot.type[1] if annot.type else ""
            if atype in ("Link", "Widget", "Popup"):
                continue
            info = annot.info or {}
            comment = (info.get("content") or "").strip()
            author = (info.get("title") or "").strip()

            highlighted = ""
            quads = annot.vertices
            if quads and len(quads) >= 4:
                rects = []
                for i in range(0, len(quads) - 3, 4):
                    pts = quads[i : i + 4]
                    xs = [p[0] for p in pts]
                    ys = [p[1] for p in pts]
                    rects.append(fitz.Rect(min(xs), min(ys), max(xs), max(ys)))
                selected = []
                for w in words:
                    wr = fitz.Rect(w[0], w[1], w[2], w[3])
                    for qr in rects:
                        inter = wr & qr
                        if not inter.is_empty and (inter.get_area() / max(wr.get_area(), 1e-6)) > 0.25:
                            selected.append((w[5], w[6], w[7], w[4]))
                            break
                selected.sort()
                highlighted = " ".join(w[3] for w in selected).strip()
            elif annot.rect and atype in ("Highlight", "Underline", "StrikeOut", "Squiggly", "Square", "Ink"):
                highlighted = page.get_textbox(annot.rect).strip().replace("\n", " ")

            if not comment and not highlighted:
                continue

            idx += 1
            items.append(
                {
                    "id": idx,
                    "page": page_no + 1,
                    "type": atype,
                    "author": author,
                    "highlighted_text": highlighted,
                    "comment": comment,
                    "rect": [round(v, 1) for v in annot.rect],
                }
            )
    doc.close()
    return items


def _extract_pdf_pypdf(pdf_path: Path) -> List[Dict[str, Any]]:
    from pypdf import PdfReader  # type: ignore

    reader = PdfReader(str(pdf_path))
    items: List[Dict[str, Any]] = []
    idx = 0
    for page_no, page in enumerate(reader.pages):
        annots = page.get("/Annots") or []
        for ref in annots:
            obj = ref.get_object()
            subtype = str(obj.get("/Subtype", "")).lstrip("/")
            if subtype in ("Link", "Widget", "Popup"):
                continue
            comment = str(obj.get("/Contents", "") or "").strip()
            author = str(obj.get("/T", "") or "").strip()
            if not comment:
                continue
            idx += 1
            items.append(
                {
                    "id": idx,
                    "page": page_no + 1,
                    "type": subtype,
                    "author": author,
                    "highlighted_text": "",
                    "comment": comment,
                    "rect": [round(float(v), 1) for v in (obj.get("/Rect") or [])],
                }
            )
    return items


def extract_pdf(pdf_path: Path) -> List[Dict[str, Any]]:
    try:
        return _extract_pdf_fitz(pdf_path)
    except ImportError:
        try:
            return _extract_pdf_pypdf(pdf_path)
        except ImportError as exc:
            raise RuntimeError(
                "PDF annotation extraction requires PyMuPDF (`pip install pymupdf`) or pypdf (`pip install pypdf`)."
            ) from exc


def extract_docx(docx_path: Path) -> List[Dict[str, Any]]:
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    w_id_attr = f"{{{ns['w']}}}id"
    w_author_attr = f"{{{ns['w']}}}author"
    w_date_attr = f"{{{ns['w']}}}date"
    tag_start = f"{{{ns['w']}}}commentRangeStart"
    tag_end = f"{{{ns['w']}}}commentRangeEnd"
    tag_t = f"{{{ns['w']}}}t"
    tag_p = f"{{{ns['w']}}}p"

    with zipfile.ZipFile(docx_path, "r") as zf:
        if "word/comments.xml" not in zf.namelist():
            return []
        comments_root = ET.fromstring(zf.read("word/comments.xml"))
        doc_root = ET.fromstring(zf.read("word/document.xml"))

    comment_map: Dict[str, Dict[str, Any]] = {}
    for c in comments_root.findall("w:comment", ns):
        cid = c.attrib.get(w_id_attr, "")
        text_parts = []
        for p in c.findall(".//w:p", ns):
            ptxt = "".join(t.text for t in p.findall(".//w:t", ns) if t.text)
            if ptxt:
                text_parts.append(ptxt)
        comment_map[cid] = {
            "author": c.attrib.get(w_author_attr, ""),
            "date": c.attrib.get(w_date_attr, ""),
            "comment": "\n".join(text_parts).strip(),
        }

    # Walk document XML in order to capture exact highlighted text for each comment range
    active_ids: List[str] = []
    anchored: Dict[str, List[str]] = {cid: [] for cid in comment_map}
    para_idx: Dict[str, int] = {}
    current_para = 0

    for elem in doc_root.iter():
        if elem.tag == tag_p:
            current_para += 1
        elif elem.tag == tag_start:
            cid = elem.attrib.get(w_id_attr, "")
            if cid in anchored:
                active_ids.append(cid)
                para_idx.setdefault(cid, current_para)
        elif elem.tag == tag_end:
            cid = elem.attrib.get(w_id_attr, "")
            if cid in active_ids:
                active_ids.remove(cid)
        elif elem.tag == tag_t and elem.text and active_ids:
            for cid in active_ids:
                anchored[cid].append(elem.text)

    items: List[Dict[str, Any]] = []
    ordered_cids = sorted(comment_map.keys(), key=lambda k: (para_idx.get(k, 10**9), int(k) if k.isdigit() else 0))
    for idx, cid in enumerate(ordered_cids, start=1):
        meta = comment_map[cid]
        items.append(
            {
                "id": idx,
                "paragraph": para_idx.get(cid),
                "type": "WordComment",
                "author": meta["author"],
                "highlighted_text": "".join(anchored.get(cid, [])).strip(),
                "comment": meta["comment"],
            }
        )
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract annotations from PDF or DOCX manuscripts.")
    parser.add_argument("input_path", help="Path to annotated .pdf or .docx file")
    parser.add_argument("--out", help="Optional path to write JSON output")
    args = parser.parse_args()

    src = Path(args.input_path)
    if not src.exists():
        print(f"[ERROR] File not found: {src}", file=sys.stderr)
        return 1

    ext = src.suffix.lower()
    if ext == ".pdf":
        items = extract_pdf(src)
    elif ext == ".docx":
        items = extract_docx(src)
    else:
        print(f"[ERROR] Unsupported extension '{ext}'. Expected .pdf or .docx.", file=sys.stderr)
        return 1

    payload = {
        "source": str(src),
        "count": len(items),
        "annotations": items,
    }

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote {len(items)} annotation(s) to {out_path}")
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
