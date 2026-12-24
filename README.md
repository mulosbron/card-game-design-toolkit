# Card Game Design Toolkit

Helps you design a card game or fix one that already exists: deckbuilders, roguelikes, trading card games and pool builders.

It checks the core loop, synergies, economy, draw odds, pacing and card text, then turns problems into changes you can test. Simulation scripts back the advice with numbers, and a Godot 4 guide covers building the game.

## Try asking

- "My deckbuilder is fun for ten minutes, then every run feels the same. Find out why."
- "I have an idea for a roguelike card game about cooking. Test the concept before we design any cards."
- "Audit this card pool for dead cards, missing synergies and rarity problems."
- "Can a player reliably draw their key card by turn three with a 12-card deck?"
- "Build the draw, discard and hand logic for this card game in Godot 4."

## Install

```bash
git clone https://github.com/mulosbron/card-game-design-toolkit ~/.claude/skills/card-game-design-toolkit
```

This is the Claude Code skills folder. For another agent that reads `SKILL.md`, clone into its skills folder instead. Then describe your task in plain language: [SKILL.md](SKILL.md) picks the mode and the agents.

## Modes

| Mode | Use it when | You get |
|---|---|---|
| **A: Improve** | You have rules, a design document, a card pool or a playable game | A ranked list of changes, each with a way to verify it. What works stays. |
| **B: From scratch** | You have an idea and nothing to preserve | A validated concept, a design document, a card pool, an economy and a 10 to 15 card prototype plan |

## Agents

| Agent | Use it for |
|---|---|
| [concept-and-core-loop-validator](agents/concept-and-core-loop-validator.md) | Core loop, concept tests, rule changes |
| [cards-gdd-architect](agents/cards-gdd-architect.md) | Game architecture, state machine and the C.A.R.D.S. design document |
| [card-pool-and-synergy-auditor](agents/card-pool-and-synergy-auditor.md) | Card pool, synergies and rarity |
| [economy-pacing-and-balance-agent](agents/economy-pacing-and-balance-agent.md) | Resources, draw odds and pacing |
| [card-ui-ux-and-copy-editor](agents/card-ui-ux-and-copy-editor.md) | Card layout, card text and digital feel |
| [playtest-and-simulation-agent](agents/playtest-and-simulation-agent.md) | Prototypes, playtests and simulations |

## What's inside

| Folder | Contents |
|---|---|
| `agents/` | Six specialist prompts |
| `references/` | Design guides and the Godot 4 implementation guide |
| `scripts/` | Simulators and card data checks |
| `tools/` | Design document template, card schema, sample card pool, audit rubric, playtest report, tested Godot deck script |

## References

| Topic | Guides |
|---|---|
| Design | [cards-framework-and-core-loop](references/cards-framework-and-core-loop.md), [innovative-mechanics-and-hybrids](references/innovative-mechanics-and-hybrids.md) |
| Cards | [card-pool-synergy-and-rarity](references/card-pool-synergy-and-rarity.md), [card-ui-ux-and-game-feel](references/card-ui-ux-and-game-feel.md) |
| Balance | [resource-systems-and-economy](references/resource-systems-and-economy.md), [roguelike-pacing-and-progression](references/roguelike-pacing-and-progression.md) |
| Build and test | [prototyping-pipeline-and-playtesting](references/prototyping-pipeline-and-playtesting.md), [godot-card-battle-implementation](references/godot-card-battle-implementation.md) |

## Scripts

Run from the toolkit folder. The samples work as they are.

```bash
# Audit the sample 15-card pool for identity, synergy, rarity, and readability
python scripts/card_pool_auditor.py tools/sample-card-pool.csv

# Simulate deck churn, discarding vs. retaining cards, and draw odds
python scripts/deck_churn_sim.py --deck-size 12 --hand-size 5 --target-copies 2 --turns 5 --curses 2

# Choose the best fit from six resource systems based on the desired tension
python scripts/resource_matrix_selector.py --priority curve_consistency --complexity medium

# Validate card data, extract iconography, and generate a preview
python scripts/card_csv_pipeline.py validate tools/sample-card-pool.csv
python scripts/card_csv_pipeline.py iconography tools/sample-card-pool.csv
python scripts/card_csv_pipeline.py export-html tools/sample-card-pool.csv --out preview_pnp.html --crop-marks

# Check roguelike pacing, RNG range, special-room count, and deck-weight pacing
python scripts/pacing_and_rng_checker.py --example
```

## Requirements

- Python 3.8 or newer, standard library only.
- Godot 4 only for the battle deck script.

## Limits

- Simulations show odds and pacing. They cannot tell you whether the game is fun, so playtest.
- The design method condenses 13 industry talks and videos. Treat its rules as strong defaults, not laws.

## Related toolkits

- [gamification-toolkit](https://github.com/mulosbron/gamification-toolkit): educational games and gamified learning
- [game-experience-engineering-toolkit](https://github.com/mulosbron/game-experience-engineering-toolkit): game feel, visuals, animation, audio and performance
- [game-asset-engineering-toolkit](https://github.com/mulosbron/game-asset-engineering-toolkit): pixel art, sprites and 3D game assets
