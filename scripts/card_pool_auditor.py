#!/usr/bin/env python3
"""
Card Pool & Synergy Auditor
Audits a Single Source of Truth CSV card/PoolItem pool against:
- Monster Train Rarity-to-Synergy mapping (Common=Soft, Uncommon=Flex, Rare=Hard)
- Strictly Better anti-pattern detection
- Hard synergy bloat warning (Griftlands anti-pattern)
- Mechanical vs Number adjustment ratio (Soulstone Survivors anti-pattern)
- 3-Timescale coverage (Per-Turn, Per-Combat, Per-Run)
- Power-to-Setup ratio outlier detection
- Copy length / reading distance budget (Golden Rule 3)
"""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

RARITY_EXPECTED_SYNERGY = {
    "Common": "Soft",
    "Uncommon": "Flex",
    "Rare": "Hard",
}


def load_cards(csv_path: Path) -> list[dict]:
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def to_int(val: str, default: int = 0) -> int:
    try:
        return int(float(val))
    except (ValueError, TypeError):
        return default


def to_bool(val: str) -> bool:
    return str(val).strip().lower() in {"true", "1", "yes", "evet"}


def detect_strictly_better(cards: list[dict]) -> list[dict]:
    """Flag simple stat-only cards that strictly dominate another card of the same type."""
    findings = []
    for i, a in enumerate(cards):
        for j, b in enumerate(cards):
            if i == j:
                continue
            if a.get("type") != b.get("type"):
                continue
            # Only compare straightforward non-mechanical or simple numeric cards
            if to_bool(a.get("has_drawback", "false")):
                continue
            cost_a, cost_b = to_int(a.get("cost")), to_int(b.get("cost"))
            dmg_a, dmg_b = to_int(a.get("damage")), to_int(b.get("damage"))
            blk_a, blk_b = to_int(a.get("block")), to_int(b.get("block"))
            drw_a, drw_b = to_int(a.get("draw")), to_int(b.get("draw"))

            strictly_higher_stat = (
                dmg_a >= dmg_b
                and blk_a >= blk_b
                and drw_a >= drw_b
                and (dmg_a > dmg_b or blk_a > blk_b or drw_a > drw_b)
            )
            if (
                cost_a <= cost_b
                and strictly_higher_stat
                and a.get("adjustment_type") == "Number"
                and a.get("synergy_type") in {"None", "Soft"}
                and b.get("rarity") == "Starter"
            ):
                findings.append(
                    {
                        "card": f"{a['id']} ({a['name']})",
                        "dominates": f"{b['id']} ({b['name']})",
                        "reason": (
                            f"Outclasses a Starter of the same type at cost <= {cost_b} "
                            f"through a purely numerical increase (Strictly Better anti-pattern)."
                        ),
                    }
                )
    return findings


def audit_pool(cards: list[dict], max_words: int = 22) -> dict:
    total = len(cards)
    if total == 0:
        return {"error": "CSV is empty."}

    rarity_counts = Counter(c.get("rarity", "Unknown") for c in cards)
    synergy_counts = Counter(c.get("synergy_type", "None") for c in cards)
    adj_counts = Counter(c.get("adjustment_type", "Number") for c in cards)
    timescale_counts = Counter(c.get("timescale", "Unknown") for c in cards)
    role_counts = Counter(c.get("synergy_role", "Unknown") for c in cards)

    non_starter = [c for c in cards if c.get("rarity") != "Starter"]
    ns_total = max(len(non_starter), 1)

    rarity_mismatches = []
    for c in non_starter:
        expected = RARITY_EXPECTED_SYNERGY.get(c.get("rarity", ""))
        actual = c.get("synergy_type", "")
        if expected and actual != expected:
            rarity_mismatches.append(
                {
                    "card": f"{c['id']} ({c['name']})",
                    "rarity": c["rarity"],
                    "expected_synergy": expected,
                    "actual_synergy": actual,
                }
            )

    power_setup_flags = []
    for c in cards:
        power = to_int(c.get("power_rating"))
        setup = to_int(c.get("setup_cost"))
        if power >= 4 and setup <= 1 and not to_bool(c.get("has_drawback", "false")):
            power_setup_flags.append(
                {
                    "card": f"{c['id']} ({c['name']})",
                    "power_rating": power,
                    "setup_cost": setup,
                    "warning": "High power with low setup cost (risk of a dominant strategy).",
                }
            )

    long_copy_flags = []
    for c in cards:
        words = len((c.get("rules_text") or "").split())
        if words > max_words:
            long_copy_flags.append(
                {
                    "card": f"{c['id']} ({c['name']})",
                    "word_count": words,
                    "limit": max_words,
                }
            )

    strictly_better = detect_strictly_better(cards)

    hard_share = synergy_counts["Hard"] / ns_total
    soft_share = synergy_counts["Soft"] / ns_total
    mech_share = (adj_counts["Mechanical"] + adj_counts["Hybrid"]) / total
    missing_timescales = [
        ts for ts in ("Per-Turn", "Per-Combat", "Per-Run") if timescale_counts[ts] == 0
    ]

    warnings = []
    if hard_share > 0.30:
        warnings.append(
            f"Hard synergy share is high ({hard_share:.0%} > 30%). Risk of the Griftlands anti-pattern."
        )
    if soft_share < 0.35:
        warnings.append(
            f"Soft synergy share is low ({soft_share:.0%} < 35%). The pool should be weighted toward Soft synergy."
        )
    if mech_share < 0.65:
        warnings.append(
            f"Mechanical/Hybrid card share is low ({mech_share:.0%} < 65%). Risk of the Soulstone Survivors anti-pattern."
        )
    if missing_timescales:
        warnings.append(f"Missing synergy timescales: {', '.join(missing_timescales)}")
    if total < 10:
        warnings.append(f"Below the MVP threshold ({total} < 10 cards). At least 10–15 cards are recommended.")

    return {
        "summary": {
            "total_cards": total,
            "non_starter_cards": len(non_starter),
            "rarity_distribution": dict(rarity_counts),
            "synergy_distribution": dict(synergy_counts),
            "adjustment_distribution": dict(adj_counts),
            "timescale_distribution": dict(timescale_counts),
            "role_distribution": dict(role_counts),
            "hard_synergy_share": round(hard_share, 3),
            "soft_synergy_share": round(soft_share, 3),
            "mechanical_or_hybrid_share": round(mech_share, 3),
        },
        "warnings": warnings,
        "strictly_better_flags": strictly_better,
        "rarity_synergy_mismatches": rarity_mismatches,
        "power_to_setup_flags": power_setup_flags,
        "long_copy_flags": long_copy_flags,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audits a pool-builder CSV for card identity, synergy, rarity, and readability."
    )
    parser.add_argument("csv_file", type=Path, help="Pool-builder CSV file path")
    parser.add_argument("--max-words", type=int, default=22, help="Maximum words per card")
    parser.add_argument("--json", action="store_true", help="Print output in JSON format")
    args = parser.parse_args()

    if not args.csv_file.exists():
        print(f"Error: File not found -> {args.csv_file}", file=sys.stderr)
        return 1

    cards = load_cards(args.csv_file)
    report = audit_pool(cards, max_words=args.max_words)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    s = report["summary"]
    print("=== CARD POOL AUDIT REPORT ===")
    print(f"Total cards: {s['total_cards']} (excluding Starter: {s['non_starter_cards']})")
    print(f"Rarity distribution: {s['rarity_distribution']}")
    print(f"Synergy distribution: {s['synergy_distribution']}")
    print(f"Adjustment type: {s['adjustment_distribution']} (Mechanical/Hybrid: {s['mechanical_or_hybrid_share']:.0%})")
    print(f"Timescales: {s['timescale_distribution']}")
    print(f"Roles: {s['role_distribution']}")

    if report["warnings"]:
        print("\n[WARNINGS]")
        for w in report["warnings"]:
            print(f"  - {w}")
    else:
        print("\n[OK] Overall pool ratios are within the target ranges.")

    if report["strictly_better_flags"]:
        print("\n[STRICTLY BETTER CANDIDATES]")
        for item in report["strictly_better_flags"]:
            print(f"  - {item['card']} > {item['dominates']}: {item['reason']}")

    if report["rarity_synergy_mismatches"]:
        print("\n[RARITY-SYNERGY MISMATCHES (Monster Train Model)]")
        for m in report["rarity_synergy_mismatches"]:
            print(
                f"  - {m['card']} [{m['rarity']}]: Expected={m['expected_synergy']}, Actual={m['actual_synergy']}"
            )

    if report["power_to_setup_flags"]:
        print("\n[POWER-TO-SETUP WARNINGS]")
        for p in report["power_to_setup_flags"]:
            print(f"  - {p['card']}: Power={p['power_rating']}, Setup={p['setup_cost']} -> {p['warning']}")

    if report["long_copy_flags"]:
        print("\n[LONG COPY / READING DISTANCE WARNINGS]")
        for lc in report["long_copy_flags"]:
            print(f"  - {lc['card']}: {lc['word_count']} words (limit: {lc['limit']})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
