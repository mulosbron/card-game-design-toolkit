#!/usr/bin/env python3
"""
Resource Matrix Selector
Recommends the optimal card-game resource architecture from the 6-model Trade-Off Matrix
(Magic Lands, One Piece Don!!, Lorcana Inkwell, Flesh & Blood Pitch, Digimon Memory Gauge,
Yu-Gi-Oh! Distributed Conditions) and suggests starter deck sizing.
"""

import argparse
import json

MODELS = {
    "variance_and_deck_ratios": {
        "model": "Main-Deck Resource Cards (Magic: The Gathering - Lands)",
        "friction_type": "Uncertainty and deck-ratio tension",
        "strengths": [
            "For a deckbuilder, deck ratios, mulligans, and every draw create high tension.",
            "Risk-reward balance in multicolor and faction play.",
        ],
        "risks": ["Mana screw (too few resources) and mana flood (drawing only resources)."],
        "guardrail": "Consider separating the resource system from player identity (Magic DON'T).",
    },
    "curve_consistency": {
        "model": "Separate Guaranteed Resource Deck (One Piece - Don!!)",
        "friction_type": "Tension around resource allocation and consistent tempo",
        "strengths": [
            "Eliminates mana screw and mana flood.",
            "The same energy resource is contested among playing units, triggering effects, and boosting attack power.",
        ],
        "risks": ["If alternative spending channels are weak, the game can become too predictable."],
        "guardrail": "Design at least 3 distinct spending channels that compete for the same resource each turn.",
    },
    "long_term_sacrifice": {
        "model": "Dual-Use Permanent Sacrifice (Lorcana - Inkwell)",
        "friction_type": "Long-term planning trade-off ('which future are you giving up?')",
        "strengths": [
            "Solves the dead-draw problem.",
            "Uninkable cards (those that cannot be turned into resources) add depth to deckbuilding decisions.",
        ],
        "risks": ["Regret over burning a key card early in the game."],
        "guardrail": "Keep Uninkable cards to 15–25% of the deck.",
    },
    "hand_role_tension": {
        "model": "Compressed Hand Role Conflict & Recycling (Flesh and Blood - Pitch)",
        "friction_type": "Immediate hand-role tension (attack vs. defense vs. resources)",
        "strengths": [
            "Spent resources aren't lost; they go to the bottom of the deck, creating late-game turn-planning decisions.",
            "Every card serves one of three roles, creating very high decision density.",
        ],
        "risks": ["High cognitive load for new players."],
        "guardrail": "For complex card text, reduce the hand size to 4 and the starter deck to 8 cards.",
    },
    "shared_opponent_tug_of_war": {
        "model": "Shared Resource Gauge (Digimon - Memory Gauge)",
        "friction_type": "Direct resource tug-of-war with the opponent (overspending and memory choking)",
        "strengths": [
            "Allows you to spend beyond your available resources.",
            "Encourages memory choking: end your turn while leaving the opponent with as little memory as possible.",
        ],
        "risks": ["Requires an AI ruleset to adapt to a solo/PvE deckbuilder."],
        "guardrail": "Define the overspending ceiling and the limit on one-turn kills (OTK).",
    },
    "explosive_archetype_combos": {
        "model": "Distributed & Conditional Economy (Yu-Gi-Oh! Model)",
        "friction_type": "Archetype-specific economy (sacrifice, graveyard, discarding, and life as a cost)",
        "strengths": [
            "Each archetype builds explosive combos around its own unique engine.",
        ],
        "risks": [
            "Without a universal mana curve, the risks of power creep, complexity, and turn-one OTKs are very high.",
        ],
        "guardrail": "Add situational, costly counterplay and a multi-turn win buffer instead of a universal turn-zero hand trap.",
    },
}

STARTER_BY_COMPLEXITY = {
    "low": {"starter_deck": 10, "hand_size": 5, "note": "Standard 2-rotation rule (10/5)."},
    "medium": {"starter_deck": 10, "hand_size": 5, "note": "Standard 2-rotation rule (10/5); iconography recommended."},
    "high": {"starter_deck": 8, "hand_size": 4, "note": "Use 8/4 (2 rotations) to keep cognitive load manageable when card text is dense."},
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Selects the best-fit resource system from six options based on the tension you want to create."
    )
    parser.add_argument(
        "--priority",
        choices=list(MODELS.keys()),
        required=True,
        help="The primary type of tension you want to create in the game",
    )
    parser.add_argument(
        "--complexity",
        choices=["low", "medium", "high"],
        default="medium",
        help="Card-text complexity level",
    )
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    rec = {
        "selected_priority": args.priority,
        "recommendation": MODELS[args.priority],
        "starter_deck_sizing": STARTER_BY_COMPLEXITY[args.complexity],
    }

    if args.json:
        print(json.dumps(rec, ensure_ascii=False, indent=2))
        return 0

    m = rec["recommendation"]
    st = rec["starter_deck_sizing"]
    print("=== RESOURCE SYSTEM SELECTION REPORT ===")
    print(f"Recommended Model: {m['model']}")
    print(f"Productive Friction: {m['friction_type']}")
    print("Strengths:")
    for s in m["strengths"]:
        print(f"  + {s}")
    print("Key Risks:")
    for r in m["risks"]:
        print(f"  - {r}")
    print(f"Design Guardrail: {m['guardrail']}")
    print(
        f"Starter Deck: {st['starter_deck']} cards / hand size {st['hand_size']} -> {st['note']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
