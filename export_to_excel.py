"""Companion Python exporter & validator for Chrome MV3 Side-Panel JSON snapshots."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill


def dedupe_and_export(records: list[dict[str, Any]], out_dir: Path) -> list[dict[str, Any]]:
    seen: set[str] = set()
    clean_rows: list[dict[str, Any]] = []
    for r in records:
        key = r.get("dedupKey") or f"{r.get('refId','')}|{r.get('entity','')}|{r.get('category','')}|{r.get('dateStr','')}"
        if key in seen:
            continue
        seen.add(key)
        clean_rows.append({
            "refId": str(r.get("refId") or ""),
            "entity": str(r.get("entity") or ""),
            "category": str(r.get("category") or ""),
            "dateStr": str(r.get("dateStr") or ""),
            "dedupKey": key,
        })

    out_dir.mkdir(parents=True, exist_ok=True)
    headers = ["refId", "entity", "category", "dateStr", "dedupKey"]
    with (out_dir / "sidepanel_records.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers)
        w.writeheader()
        w.writerows(clean_rows)

    wb = Workbook()
    ws = wb.active
    ws.title = "MV3 Extracted Listings"
    ws.freeze_panes = "A2"
    ws.append(headers)
    h_fill = PatternFill("solid", fgColor="0F172A")
    h_font = Font(color="FFFFFF", bold=True)
    for c in ws[1]:
        c.fill = h_fill
        c.font = h_font
        c.alignment = Alignment(horizontal="center")

    for r in clean_rows:
        ws.append([r[h] for h in headers])

    for col in ws.columns:
        max_len = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 5, 42)
    wb.save(out_dir / "sidepanel_records.xlsx")
    return clean_rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert MV3 Side-Panel JSON exports into deduplicated Excel/CSV.")
    parser.add_argument("--input", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("out"))
    args = parser.parse_args()

    if args.input and args.input.exists():
        records = json.loads(args.input.read_text(encoding="utf-8"))
    else:
        records = [
            {"refId": "LST-90**", "entity": "Ac** Su**** Co.", "category": "Hardware", "dateStr": "2026-12-09"},
            {"refId": "LST-91**", "entity": "No******* Lo******* LLC", "category": "Freight", "dateStr": "2026-12-10"},
            {"refId": "LST-90**", "entity": "Ac** Su**** Co.", "category": "Hardware", "dateStr": "2026-12-09"},
        ]

    clean = dedupe_and_export(records, args.output_dir)
    print(f"[OK] Deduplicated {len(records)} -> {len(clean)} unique rows in {args.output_dir}")


if __name__ == "__main__":
    main()
