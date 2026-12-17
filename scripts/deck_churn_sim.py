#!/usr/bin/env python3
"""
Deck Churn, Hypergeometric Draw & Dilution Simulator
Models:
- 2-Rotation Starter Deck Rule (10/5 or 8/4)
- Hypergeometric probability of seeing >=1 copy of target card(s) by Turn N
- Hand Discard (standard deckbuilder) vs Hand Retention (Arcane Path anti-pattern)
- Deck Bloat / Curse Dilution trade-off (Dominion / Bag of Dreams)
"""

import argparse
import json
import math


def hypergeom_at_least_one(population: int, successes: int, draws: int) -> float:
    """Probability of drawing at least 1 success in `draws` without replacement."""
    if successes <= 0 or draws <= 0 or population <= 0:
        return 0.0
    if draws >= population or successes >= population:
        return 1.0
    if population - successes < draws:
        return 1.0
    prob_zero = math.comb(population - successes, draws) / math.comb(population, draws)
    return 1.0 - prob_zero


def simulate(
    deck_size: int,
    hand_size: int,
    target_copies: int,
    turns: int,
    retain_draw_per_turn: int,
    curses: int,
) -> dict:
    total_deck = deck_size + curses
    rotations_in_2_turns = (2 * hand_size) / total_deck if total_deck > 0 else 0.0

    # Standard deckbuilder: discard hand each turn, draw `hand_size` cards per turn
    cards_seen_discard_mode = min(total_deck, turns * hand_size)
    prob_see_target_discard = hypergeom_at_least_one(
        total_deck, target_copies, cards_seen_discard_mode
    )

    # Hand retention (Arcane Path anti-pattern): opening hand + `retain_draw_per_turn` per subsequent turn
    cards_seen_retain_mode = min(total_deck, hand_size + max(0, turns - 1) * retain_draw_per_turn)
    prob_see_target_retain = hypergeom_at_least_one(
        total_deck, target_copies, cards_seen_retain_mode
    )

    # Opening hand odds
    prob_opening_target = hypergeom_at_least_one(total_deck, target_copies, hand_size)
    prob_opening_curse = hypergeom_at_least_one(total_deck, curses, hand_size)

    # Dilution vs Removal comparison (+3 normal cards vs -1 curse)
    prob_curse_after_dilute = hypergeom_at_least_one(total_deck + 3, curses, hand_size)
    prob_curse_after_remove = hypergeom_at_least_one(
        max(1, total_deck - 1), max(0, curses - 1), hand_size
    )

    starter_recommendation = (
        "Meets the 2-rotation rule (ideal: 10/5 or 8/4 for complex text)."
        if 0.85 <= rotations_in_2_turns <= 1.15
        else (
            f"You'll see {rotations_in_2_turns:.0%} of the deck in 2 turns. "
            f"Target deck size for the 2-rotation rule: {2 * hand_size} cards."
        )
    )

    return {
        "inputs": {
            "base_deck_size": deck_size,
            "curses_or_clogs": curses,
            "total_deck_size": total_deck,
            "hand_size": hand_size,
            "target_copies": target_copies,
            "combat_turns": turns,
            "retain_draw_per_turn": retain_draw_per_turn,
        },
        "starter_2_rotation_check": {
            "deck_coverage_in_2_turns": round(rotations_in_2_turns, 3),
            "note": starter_recommendation,
        },
        "churn_comparison": {
            "standard_discard_mode": {
                "cards_seen": cards_seen_discard_mode,
                "prob_see_target_by_turn_n": round(prob_see_target_discard, 4),
            },
            "hand_retention_mode": {
                "cards_seen": cards_seen_retain_mode,
                "prob_see_target_by_turn_n": round(prob_see_target_retain, 4),
            },
            "churn_visibility_loss": round(prob_see_target_discard - prob_see_target_retain, 4),
        },
        "opening_hand_odds": {
            "prob_at_least_1_target": round(prob_opening_target, 4),
            "prob_at_least_1_curse": round(prob_opening_curse, 4),
        },
        "curse_mitigation_comparison": {
            "baseline_opening_curse_prob": round(prob_opening_curse, 4),
            "after_diluting_with_3_cards": round(prob_curse_after_dilute, 4),
            "after_removing_1_curse": round(prob_curse_after_remove, 4),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Simulates deck churn, discarding vs. hand retention, and hypergeometric draw probability."
    )
    parser.add_argument("--deck-size", type=int, default=12, help="Base deck size")
    parser.add_argument("--hand-size", type=int, default=5, help="Cards drawn per turn")
    parser.add_argument("--target-copies", type=int, default=1, help="Number of copies of the target or new card in the deck")
    parser.add_argument("--turns", type=int, default=5, help="Average combat length (turns)")
    parser.add_argument("--retain-draw", type=int, default=1, help="Cards drawn per turn in hand-retention mode")
    parser.add_argument("--curses", type=int, default=0, help="Number of curses, clogs, or victory cards that dilute the deck")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    result = simulate(
        deck_size=args.deck_size,
        hand_size=args.hand_size,
        target_copies=args.target_copies,
        turns=args.turns,
        retain_draw_per_turn=args.retain_draw,
        curses=args.curses,
    )

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    ch = result["churn_comparison"]
    op = result["opening_hand_odds"]
    cm = result["curse_mitigation_comparison"]
    print("=== DECK CHURN & DRAW PROBABILITY SIMULATION ===")
    print(f"Total deck: {result['inputs']['total_deck_size']} | Hand: {args.hand_size} | Combat: {args.turns} turns")
    print(f"2-Rotation Check: {result['starter_2_rotation_check']['note']}")
    print(
        f"Standard Discard Mode -> {ch['standard_discard_mode']['cards_seen']} cards seen | "
        f"Target card seen: {ch['standard_discard_mode']['prob_see_target_by_turn_n']:.1%}"
    )
    print(
        f"Hand Retention (Arcane) -> {ch['hand_retention_mode']['cards_seen']} cards seen | "
        f"Target card seen: {ch['hand_retention_mode']['prob_see_target_by_turn_n']:.1%}"
    )
    print(f"Deck-Churn Visibility Loss -> {ch['churn_visibility_loss']:.1%}")
    print(f"Target in Opening Hand -> {op['prob_at_least_1_target']:.1%}")
    if args.curses > 0:
        print(
            f"Curse/Clog Probability -> Baseline: {cm['baseline_opening_curse_prob']:.1%} | "
            f"Diluted with +3 Cards: {cm['after_diluting_with_3_cards']:.1%} | "
            f"After Removing 1 Curse: {cm['after_removing_1_curse']:.1%}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
