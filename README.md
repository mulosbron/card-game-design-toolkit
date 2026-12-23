# Card Game Design Toolkit

A complete toolkit for designing new card games and improving existing deckbuilders, roguelikes, trading-card games, and pool-builders. It includes **skills**, **agents**, **tools**, **scripts**, and **references** distilled from 13 industry design resources, plus a Godot 4 implementation guide.

## Choose a Mode

- **Mode A: Improve an Existing Game:** Use when you already have a concept, rules, GDD, prototype, card pool, or playable game. Diagnose the current design, preserve what works, and produce prioritized, testable improvements.
- **Mode B: Build from Scratch:** Use when starting a new game with no existing design to preserve. Validate the concept first, then build the architecture, initial pool and economy, and MVP prototype plan.

If the intended mode is unclear, ask before starting. Do not turn an improvement request into a full redesign without the user's approval.

## Directory Structure

- `SKILL.md`: Mode selection, end-to-end workflows, specialist routing, and design checks.
- `agents/`: Six specialist prompts for concept validation, C.A.R.D.S. architecture, card-pool synergy, economy/pacing, card UI/game feel, and playtesting/simulation.
- `tools/`: A fillable C.A.R.D.S. GDD template, `PoolItem` JSON schema, sample 15-card MVP CSV, iconography glossary template, machine-readable audit rubric (YAML), playtest report template, and a tested Godot 4 battle deck script.
- `scripts/`: Five CLI tools for analysis, simulation, and generation, using only the Python 3 standard library.
- `references/`: Eight in-depth reference documents covering principles, example games, anti-patterns, and formulas from 13 YouTube sources, and Godot 4 card battle implementation.

## Mode A: Improve an Existing Game

Start with the current rules/GDD, the specific problem, card data, and any playtest evidence. Route to the relevant agents rather than running every workflow by default:

- Core loop or rule change: `agents/concept-and-core-loop-validator.md`
- Architecture or state machine: `agents/cards-gdd-architect.md`
- Card pool, synergy, or rarity: `agents/card-pool-and-synergy-auditor.md`
- Economy, draw odds, or pacing: `agents/economy-pacing-and-balance-agent.md`
- Card readability, copy, or digital feel: `agents/card-ui-ux-and-copy-editor.md`
- Prototype or playtest issues: `agents/playtest-and-simulation-agent.md`
- Building or fixing the game in Godot 4: `references/godot-card-battle-implementation.md`

Use measurements when available; return a prioritized improvement plan and a way to verify each change.

## Mode B: Build from Scratch

Follow the sequence in `SKILL.md`: validate the concept and core loop, create the C.A.R.D.S. GDD, design the pool and economy, define card presentation, then prototype and playtest a 10–15-card MVP.

## Quick Start: CLI Tools

All scripts run directly with the Python 3.8+ standard library:

```bash
# Audit the sample 15-card pool for identity, synergy, rarity, and readability
python3 scripts/card_pool_auditor.py tools/sample-card-pool.csv

# Simulate deck churn, discarding vs. retaining cards, and draw odds
python3 scripts/deck_churn_sim.py --deck-size 12 --hand-size 5 --target-copies 2 --turns 5 --curses 2

# Choose the best fit from six resource systems based on the desired tension
python3 scripts/resource_matrix_selector.py --priority curve_consistency --complexity medium

# Validate card data, extract iconography, and generate a preview
python3 scripts/card_csv_pipeline.py validate tools/sample-card-pool.csv
python3 scripts/card_csv_pipeline.py iconography tools/sample-card-pool.csv
python3 scripts/card_csv_pipeline.py export-html tools/sample-card-pool.csv --out preview_pnp.html --crop-marks

# Check roguelike pacing, RNG range, special-room count, and deck-weight pacing
python3 scripts/pacing_and_rng_checker.py --example
```
