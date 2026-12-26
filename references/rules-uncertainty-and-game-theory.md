# Rules, Uncertainty, Information, Cybernetics, and Game Theory

This reference adapts core formal-system frameworks from Katie Salen Tekinbaş and Eric Zimmerman's *Rules of Play* (*Oyunun Temelleri*, Unit 2: Rules) directly to card games, deckbuilders, and pool-builders.

## Three Levels of Rules in Card Games

Separate formal logic from printed text and table etiquette when auditing a ruleset:

- **Constituative Rules (Abstract Math):** The underlying deck-cycle math, probability distributions, action economy, and win/loss state machine. Changes here alter the game's core identity.
- **Operational Rules (Printed Text & Turn Structure):** Card wording, phase order, stack/chain resolution, and zone transitions. Must be unambiguous—if players argue over timing or edge cases, operational rules are underspecified.
- **Implicit Rules (Table & Meta Norms):** Expected turn speed, mulligan etiquette, casual vs. competitive deckbuilding norms, and multiplayer politics. In digital card games, critical implicit rules (e.g., stalling/roping) must be enforced operationally via turn timers and priority passes.

## Meaningful Play and the Five-Stage Choice Audit

Every card play must be both **discernible** (the player immediately sees what triggered, changed, or resolved) and **integrated** (the play meaningfully shifts future turns, deck composition, or win-condition progress).

Audit sluggish or confusing turns against the **Choice Molecule**:
1. **Pre-choice state:** Can the player read board threat, remaining deck odds, and enemy intent?
2. **Choice conveyance:** Are legal targets, costs, and synergy triggers clear before committing?
3. **Choice execution:** Is playing/targeting crisp, reversible until committed, and free of accidental misclicks?
4. **System outcome:** Does the card create a real trade-off (tempo vs. value, deck thinning vs. immediate output)?
5. **Outcome conveyance:** Are triggers, discard/exhaust destinations, and stack resolutions visually and log-traceable?

## Information Systems: Public, Private, and Hidden

Card games thrive on **imperfect information**. Explicitly map every zone into three visibility tiers:

| Information Tier | Typical Card Zones | Design Function |
|---|---|---|
| **Public (Known to all)** | Board/play area, discard/graveyard, life/score totals, market row, visible enemy intent | Anchors tactical calculation and fair counterplay. |
| **Private (Known to one player)** | Player's hand, face-down traps/secrets, drafted sideboard | Creates bluffing, reading opponents, and hidden tempo spikes. |
| **Hidden (Known to no one)** | Shuffled draw pile, unrevealed event/map nodes, face-down prize cards | Generates suspense, risk management, and press-your-luck tension. |

- **Bluffing requires credible ambiguity:** If only one playable secret or instant exists at 2 mana, private information collapses into public information. Design at least 2–3 plausible plays at key cost breakpoints.
- **Information theory (Signal vs. Noise):** Too many simultaneous triggers, keywords, or hidden modifiers turn signal into noise (high Shannon entropy without readability). Use **redundancy** (icon + color + short keyword) for critical state cues.

## Uncertainty Systems: Chance vs. Strategic Uncertainty

Distinguish two sources of uncertainty when diagnosing "too much RNG" complaints:

- **Pure Chance (Input/Output Randomness):** Shuffling, draw order, random targets, loot rolls.
  - *Input randomness* (drawing a hand, then deciding how to play it) feels fair and tactical.
  - *Output randomness* (playing a card, then rolling to see if it whiffs) feels punishing unless paired with odds mitigation or press-your-luck agency.
- **Strategic Uncertainty:** Not knowing which line the opponent (or shifting encounter) will take, even with low randomness.
- **Macro vs. Micro Uncertainty:** A game can have deterministic micro-rules (exact card damage) while maintaining rich macro-uncertainty (deck draw order + branching run map).
- **Feeling of Randomness:** Players judge fairness by *perceived* streaks, not long-run averages. Use bounded RNG, mulligans, scry/tutor effects, or pseudo-random bag/deck structures when streaks feel unfair.

## Cybernetic Feedback Loops: Snowballing vs. Comeback

Every card economy contains cybernetic loops that either amplify leads or pull matches back toward parity:

| Loop Type | Card-Game Mechanism | Benefit | Risk |
|---|---|---|---|
| **Positive Feedback (Amplifying)** | Winning combat grants gold/cards/board control, making the next fight easier; unblocked creatures keep dealing damage and drawing cards. | Rewards strong drafting and ensures matches actually conclude. | Runaway leader / snowballing: early high-roll decides the match turns before it ends. |
| **Negative Feedback (Balancing)** | Comeback draw when behind, deck-clogging victory cards (*Dominion*), escalating boss scaling, catch-up bounty/shield mechanics (*Duel Masters* / *Pokemon* prize-like dynamics). | Preserves tension and gives trailing players a recovery path. | Over-tuned rubber-banding punishes early smart play and stalls the endgame. |

**Audit rule:** Check whether a player who falls behind on Turn 2–3 still has meaningful comeback decisions, and whether a player ahead on Turn 6 can close the game cleanly without endless stalling.

## Game Theory Checks for Card Balance

Use lightweight game-theory diagnostics during pool and balance audits:

- **Dominant Strategy:** A card, line, or archetype that outperforms all alternatives regardless of what the opponent or encounter does. Dominant cards collapse the possibility space—nerf via cost, numbers, or narrower synergy.
- **Degenerate Strategy:** A legal but unintended low-risk/high-reward exploit (infinite zero-cost loops, lockouts, stalling for deck-out) that bypasses the core dilemma. Patch structurally, not just by tweaking one number.
- **Payoff Matrix & Saddle Points:** For key symmetric or Rock-Paper-Scissors matchup choices (e.g., Aggro / Control / Combo or Attack / Block / Bluff), sketch a quick payoff matrix. If one cell is a pure **saddle point** (one strictly optimal move every time), players stop adapting; shift payoffs so a **mixed strategy** (contextual adaptation) is required.
- **Zero-Sum vs. Non-Zero-Sum (Multiplayer):** In 3+ player card games, non-zero-sum incentives create alliances, negotiation, and kingmaking. Explicitly design win conditions and hidden objectives if multiplayer politics are desired—or constrain targeting if they are not.

## Breaking the Rules: Designing Against Five Player Types

Test card pools and rules against all five Salen & Zimmerman player archetypes:

1. **Standard Player:** Plays synergies as telegraphed; tests clarity and core fun.
2. **Dedicated Player:** Theorycrafts optimal ratios, breaks combos, discovers degenerate loops. *Essential during late playtesting.*
3. **Unsportsmanlike Player:** Exploits implicit norms (slow-play, deliberate kingmaking, non-interactive stall decks). Fix with explicit operational rules (turn timers, fatigue/mill clocks, active win pressure).
4. **Cheat:** Manipulates hidden information or client state. In digital games, enforce server/host-authoritative shuffle, draw, and validation.
5. **Spoil-Sport:** Refuses to play toward the goal or disrupts shared tables. Limit griefing vectors in multiplayer formats.
