#!/usr/bin/env python3
"""
Roguelike Pacing, Bounded RNG & Weight-Speed Economy Checker
Validates:
- 80/20 Combat vs Non-Combat rhythm
- Special rooms per floor (2-6) & free Secret Room presence
- Bounded starting RNG variance band & minimum prep fights before first elite
- Deck Weight-Speed auto-battler tempo (Top Deck Automaton model)
- Micro-VFX 60 FPS frame timing reference
"""

import argparse
import json
from pathlib import Path

EXAMPLE_CONFIG = {
    "combat_nodes": 16,
    "non_combat_nodes": 4,
    "special_rooms_per_floor": 3,
    "has_free_secret_room": True,
    "prep_fights_before_first_elite": 3,
    "starting_stat_min": 42,
    "starting_stat_max": 50,
    "has_recovery_buffer": True,
    "has_punching_bag_enemies_late": True,
    "has_archetype_counter_boss": True,
    "deck_card_weights": [1.0, 1.0, 0.8, 1.2, 0.5, 0.7, 1.5, 2.0, 2.5],
    "base_play_interval_sec": 1.2,
}

MICRO_VFX_60FPS = {
    "damage_taken_undermine": {
        "sprite_white_flash_frames": 1,
        "screen_red_vignette_frames": 2,
    },
    "melee_hit_gungeon_casey": {
        "weapon_extend_frames": 1,
        "impact_white_circle_hold_frames": 5,
        "impact_circle_shatter_frames": 4,
    },
}


def check_config(cfg: dict) -> dict:
    combat = cfg.get("combat_nodes", 0)
    non_combat = cfg.get("non_combat_nodes", 0)
    total_nodes = max(combat + non_combat, 1)
    combat_ratio = combat / total_nodes

    special_rooms = cfg.get("special_rooms_per_floor", 0)
    prep_fights = cfg.get("prep_fights_before_first_elite", 0)
    smin = cfg.get("starting_stat_min", 1)
    smax = cfg.get("starting_stat_max", 1)
    variance_pct = ((smax - smin) / max(smin, 1)) * 100.0

    weights = cfg.get("deck_card_weights", [])
    avg_weight = sum(weights) / len(weights) if weights else 1.0
    base_interval = cfg.get("base_play_interval_sec", 1.2)
    effective_interval = round(base_interval * avg_weight, 3)

    issues = []
    if not (0.75 <= combat_ratio <= 0.85):
        issues.append(
            f"Combat share is {combat_ratio:.0%} (target: 75–85% / 80–20 rhythm)."
        )
    if not (2 <= special_rooms <= 6):
        issues.append(
            f"Special rooms per floor: {special_rooms} (target: 2–6)."
        )
    if not cfg.get("has_free_secret_room", False):
        issues.append("Free secret room missing; add a breather for the economy.")
    if prep_fights < 3:
        issues.append(
            f"Prep fights before the first elite: {prep_fights} (< 3). Risk of an early Wildfrost RNG trap."
        )
    if variance_pct > 20.0:
        issues.append(
            f"Starting stat RNG variance: {variance_pct:.1f}% (> 20%). Use bounded RNG."
        )
    if not cfg.get("has_recovery_buffer", False):
        issues.append("Recovery buffer missing; risk of a difficulty roller coaster.")
    if not cfg.get("has_punching_bag_enemies_late", False):
        issues.append("Punching-bag enemies missing from later floors; fewer opportunities to test new builds.")
    if not cfg.get("has_archetype_counter_boss", False):
        issues.append("Archetype-counter boss missing; dominant strategies may go unchecked.")

    return {
        "metrics": {
            "combat_ratio": round(combat_ratio, 3),
            "special_rooms_per_floor": special_rooms,
            "prep_fights_before_first_elite": prep_fights,
            "starting_stat_variance_pct": round(variance_pct, 1),
            "avg_deck_weight": round(avg_weight, 2),
            "effective_card_play_interval_sec": effective_interval,
        },
        "status": "PASS" if not issues else "WARNINGS",
        "issues": issues,
        "micro_vfx_60fps_reference": MICRO_VFX_60FPS,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Checks roguelike pacing (80/20), bounded RNG, room balance, and the weight-speed economy."
    )
    parser.add_argument("--config", type=Path, help="Path to a JSON configuration file")
    parser.add_argument("--example", action="store_true", help="Run with the built-in example configuration")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    if args.example:
        cfg = EXAMPLE_CONFIG
    elif args.config and args.config.exists():
        cfg = json.loads(args.config.read_text(encoding="utf-8"))
    else:
        parser.error("Use --example or provide a valid --config <file.json>.")
        return 2

    res = check_config(cfg)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    m = res["metrics"]
    print("=== ROGUELIKE PACING & RNG AUDIT REPORT ===")
    print(f"Status: {res['status']}")
    print(f"Combat / Non-combat Ratio: {m['combat_ratio']:.0%} combat / {1 - m['combat_ratio']:.0%} non-combat")
    print(f"Special Rooms per Floor: {m['special_rooms_per_floor']}")
    print(f"Prep Fights Before Elite: {m['prep_fights_before_first_elite']} fights")
    print(f"Starting Stat Variance: {m['starting_stat_variance_pct']}%")
    print(
        f"Weight-Speed Economy: Avg. Weight {m['avg_deck_weight']} -> "
        f"Effective Play Interval {m['effective_card_play_interval_sec']} s"
    )
    if res["issues"]:
        print("\n[WARNINGS]")
        for i in res["issues"]:
            print(f"  - {i}")
    else:
        print("\n[OK] All pacing, RNG, and encounter checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
