#!/usr/bin/env python3
"""
Single Source of Truth CSV-to-Card Pipeline
Supports:
- `validate`: Validates CSV against required PoolItem schema fields.
- `mock`: Generates a 15-minute Proof of Concept placeholder CSV deck.
- `iconography`: Scans rules_text for repeated phrases (Golden Rule 4) and suggests icons.
- `export-html`: Generates a printable HTML card sheet with toggleable Crop Marks
  (on for Physical Print-and-Play, off for Digital Tabletopia/TTS/Screentop prep)
  and top-left fanning-safe critical stats (Golden Rule 1).
"""

import argparse
import csv
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

REQUIRED_COLUMNS = [
    "id",
    "name",
    "unit_form",
    "faction",
    "type",
    "rarity",
    "cost",
    "synergy_type",
    "adjustment_type",
    "timescale",
    "setup_cost",
    "power_rating",
    "rules_text",
]


def cmd_validate(csv_path: Path) -> int:
    if not csv_path.exists():
        print(f"Error: File not found -> {csv_path}", file=sys.stderr)
        return 1
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in headers]
        rows = list(reader)

    errors = []
    if missing_cols:
        errors.append(f"Missing required columns: {', '.join(missing_cols)}")

    seen_ids = set()
    for idx, r in enumerate(rows, start=2):
        cid = (r.get("id") or "").strip()
        if not cid:
            errors.append(f"Row {idx}: id is empty.")
        elif cid in seen_ids:
            errors.append(f"Row {idx}: duplicate id ({cid}).")
        seen_ids.add(cid)
        if not (r.get("name") or "").strip():
            errors.append(f"Row {idx}: name is empty.")

    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"[OK] Validated {len(rows)} cards/PoolItems against the Single Source of Truth.")
    return 0


def cmd_mock(count: int, out_path: Path) -> int:
    """Generate a 15-minute PoC mock dataset with varied rarities and synergies."""
    headers = [
        "id", "name", "unit_form", "faction", "type", "rarity", "cost", "weight",
        "damage", "block", "draw", "synergy_type", "synergy_role", "adjustment_type",
        "timescale", "setup_cost", "power_rating", "has_drawback", "fallback_action",
        "keywords", "rules_text", "flavor_shorthand",
    ]
    rows = []
    for i in range(1, count + 1):
        if i <= 2:
            rarity, syn, role, adj, ts, cost, setup, pwr = "Starter", "Soft", "Bridge", "Number", "Per-Turn", 1, 1, 1
            text = "Deal 5 damage." if i == 1 else "Gain 5 block."
            ctype = "Attack" if i == 1 else "Defense"
        elif i <= max(3, int(count * 0.55)):
            rarity, syn, role, adj, ts, cost, setup, pwr = "Common", "Soft", "Bridge", "Mechanical", "Per-Turn", 1, 1, 2
            text = f"Deal {3 + (i % 3)} damage. Apply 1 Mark."
            ctype = "Attack"
        elif i <= max(4, int(count * 0.85)):
            rarity, syn, role, adj, ts, cost, setup, pwr = "Uncommon", "Flex", "Enabler", "Mechanical", "Per-Combat", 1, 2, 3
            text = "Draw 2 cards. Discard 1 card. Gain 3 block."
            ctype = "Skill"
        else:
            rarity, syn, role, adj, ts, cost, setup, pwr = "Rare", "Hard", "Finisher", "Mechanical", "Per-Run", 2, 4, 5
            text = "Deal 18 damage to all enemies if target has 3+ Mark."
            ctype = "Attack"

        rows.append(
            {
                "id": f"POC-{i:03d}",
                "name": f"Mock Card {i}",
                "unit_form": "card",
                "faction": ["Neutral", "Alpha", "Beta"][i % 3],
                "type": ctype,
                "rarity": rarity,
                "cost": cost,
                "weight": round(0.8 + (cost * 0.4), 1),
                "damage": 5 if ctype == "Attack" else 0,
                "block": 5 if ctype == "Defense" else 0,
                "draw": 2 if ctype == "Skill" else 0,
                "synergy_type": syn,
                "synergy_role": role,
                "adjustment_type": adj,
                "timescale": ts,
                "setup_cost": setup,
                "power_rating": pwr,
                "has_drawback": "false",
                "fallback_action": "1 Basic Resource",
                "keywords": "Mark" if "Mark" in text else "Basic",
                "rules_text": text,
                "flavor_shorthand": f"PoC placeholder art brief #{i}.",
            }
        )

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[OK] Generated {count} 15-minute PoC mock cards -> {out_path}")
    return 0


def cmd_iconography(csv_path: Path, min_freq: int, out_json: Path | None) -> int:
    """Detect repeated normalized phrases across cards to build an iconography glossary."""
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    phrase_counter: Counter[str] = Counter()
    for r in rows:
        text = r.get("rules_text") or ""
        # Normalize numbers to X and split into sentence clauses
        norm = re.sub(r"\b\d+\b", "X", text)
        for clause in re.split(r"[.;,]", norm):
            cleaned = clause.strip()
            if len(cleaned.split()) >= 2:
                phrase_counter[cleaned] += 1

    candidates = [
        {"phrase_pattern": phrase, "occurrences": cnt, "suggested_token": f"[ICON_{idx}]"}
        for idx, (phrase, cnt) in enumerate(phrase_counter.most_common(), start=1)
        if cnt >= min_freq
    ]

    payload = {"source_csv": str(csv_path), "min_frequency": min_freq, "candidates": candidates}
    if out_json:
        out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[OK] Saved {len(candidates)} iconography candidates -> {out_json}")
    else:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def cmd_export_html(csv_path: Path, out_html: Path, crop_marks: bool) -> int:
    """Export cards to a clean HTML print/digital sheet following the 5 Golden Rules."""
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    crop_css = (
        "outline: 1px dashed #999; outline-offset: 4px;"
        if crop_marks
        else "outline: none;"
    )
    mode_label = "Print-and-Play (Crop Marks ON)" if crop_marks else "Digital Playtest (Crop Marks OFF)"

    cards_html = []
    for r in rows:
        name = html.escape(r.get("name", ""))
        cost = html.escape(r.get("cost", "0"))
        ctype = html.escape(r.get("type", ""))
        rarity = html.escape(r.get("rarity", ""))
        faction = html.escape(r.get("faction", ""))
        rules = html.escape(r.get("rules_text", ""))
        flavor = html.escape(r.get("flavor_shorthand", ""))
        cid = html.escape(r.get("id", ""))

        cards_html.append(
            f"""
            <div class="card rarity-{rarity.lower()}">
              <div class="top-bar">
                <div class="top-left-fan">
                  <span class="cost">{cost}</span>
                  <span class="type-pill">{ctype}</span>
                </div>
                <div class="title">{name}</div>
              </div>
              <div class="art-box">
                <div class="art-brief">{flavor}</div>
              </div>
              <div class="rules-box">{rules}</div>
              <div class="footer">
                <span>{faction} • {rarity}</span>
                <span>{cid}</span>
              </div>
            </div>
            """
        )

    doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Card Sheet - {html.escape(mode_label)}</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #f4f5f7; margin: 20px; color: #111; }}
    h1 {{ font-size: 16px; margin-bottom: 14px; color: #333; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, 63mm); gap: 8mm; }}
    .card {{
      width: 63mm; height: 88mm; background: #fff; border: 2px solid #222; border-radius: 3mm;
      box-sizing: border-box; padding: 3mm; display: flex; flex-direction: column; justify-content: space-between;
      {crop_css}
    }}
    .rarity-rare {{ border-color: #b8860b; }}
    .rarity-uncommon {{ border-color: #2980b9; }}
    .top-bar {{ display: flex; align-items: center; gap: 6px; }}
    .top-left-fan {{ display: flex; flex-direction: column; align-items: center; min-width: 28px; }}
    .cost {{
      width: 24px; height: 24px; border-radius: 50%; background: #111; color: #fff;
      font-weight: 800; font-size: 13px; display: flex; align-items: center; justify-content: center;
    }}
    .type-pill {{ font-size: 8px; text-transform: uppercase; letter-spacing: 0.4px; margin-top: 2px; color: #444; }}
    .title {{ font-weight: 700; font-size: 12px; line-height: 1.2; }}
    .art-box {{
      flex: 1; margin: 6px 0; background: #eef1f5; border: 1px solid #d0d7de; border-radius: 2mm;
      display: flex; align-items: center; justify-content: center; padding: 6px; text-align: center;
    }}
    .art-brief {{ font-size: 9px; color: #555; font-style: italic; }}
    .rules-box {{
      min-height: 20mm; background: #fafafa; border: 1px solid #ddd; border-radius: 2mm;
      padding: 5px; font-size: 10.5px; line-height: 1.35; font-weight: 500;
    }}
    .footer {{ display: flex; justify-content: space-between; font-size: 8px; color: #666; margin-top: 4px; }}
    @media print {{ body {{ background: #fff; margin: 5mm; }} h1 {{ display: none; }} }}
  </style>
</head>
<body>
  <h1>{html.escape(mode_label)} — {len(rows)} Cards (Fanning-safe top-left stats)</h1>
  <div class="grid">{''.join(cards_html)}</div>
</body>
</html>
"""
    out_html.write_text(doc, encoding="utf-8")
    print(f"[OK] Generated an HTML sheet with {len(rows)} cards ({mode_label}) -> {out_html}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Single-source-of-truth CSV-to-card pipeline.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate the CSV schema")
    p_val.add_argument("csv_file", type=Path)

    p_mock = sub.add_parser("mock", help="Generate a 15-minute PoC mock CSV")
    p_mock.add_argument("--count", type=int, default=15)
    p_mock.add_argument("--out", type=Path, required=True)

    p_ico = sub.add_parser("iconography", help="Extract iconography candidates from repeated phrases")
    p_ico.add_argument("csv_file", type=Path)
    p_ico.add_argument("--min-freq", type=int, default=2)
    p_ico.add_argument("--out", type=Path, default=None)

    p_exp = sub.add_parser("export-html", help="Generate a Print-and-Play or digital HTML card sheet")
    p_exp.add_argument("csv_file", type=Path)
    p_exp.add_argument("--out", type=Path, required=True)
    p_exp.add_argument("--crop-marks", action="store_true", help="Enable crop marks for physical printing")

    args = parser.parse_args()
    if args.command == "validate":
        return cmd_validate(args.csv_file)
    if args.command == "mock":
        return cmd_mock(args.count, args.out)
    if args.command == "iconography":
        return cmd_iconography(args.csv_file, args.min_freq, args.out)
    if args.command == "export-html":
        return cmd_export_html(args.csv_file, args.out, args.crop_marks)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
