# C.A.R.D.S. Five-Layer Card Game GDD Template

> **Project Name:** [Project Name]  
> **Genre / Format:** [Roguelike Deckbuilder / PvP TCG / LCG / Hybrid / Pool-Builder]  
> **Unit Abstraction (`PoolItem`):** [Card / Die / Orb / Grid Item / Claw Object]

## 0. Core Gimmick and Concept Gate

- **Essential Core Gimmick:** [The structural difference that sets the game apart when its theme is stripped away]
- **Core Action:** [The fundamental action the player takes each turn]
- **Core Purpose:** [The outcome the player wants to achieve with this action]
- **Interesting Decision:** [The cost or opportunity cost created by the action]
- **Structural Impact Test:** [How does this gimmick connect long-term deckbuilding to turn-by-turn piloting?]

## 1. C — Collection (Collection, Distribution, and Meta-Progression)

- **Distribution / Progression Model:** [Pure Roguelike (new pool) / Roguelite (permanent stats) / Fixed LCG / Random Booster]
- **Rarity and Synergy Mapping (Monster Train Model):**
  - Common (%[60]): Soft synergy + early-game bridges
  - Uncommon (%[28]): Flex synergy (catalysts)
  - Rare (%[12]): Hard synergy / build-around / signature boss cards
- **Pre-Run Customization (Build Seeding):** [Variants, Keepsake, Heat/difficulty modifiers]
- **Unlock Limits:** [Core classes/styles should not be locked behind excessively difficult tasks]

## 2. A — Aim (Goal, Win Condition, and Strategic Variance)

- **Win Condition Type:** [Value to Defend (HP/Vault/Deck-Out) / Value to Obtain (Victory Points) / Countdown Clock]
- **Asymmetry:** [Symmetric / Asymmetric roles]
- **Faction / Class / Color Identity Matrix:**

| Group / Class | Core Mechanical Identity | Constraint / Weakness | Signature Boss / Finisher |
| :--- | :--- | :--- | :--- |
| [Group 1] | [e.g., Sacrifice and deck thinning] | [e.g., Low defense] | [Card Name] |
| [Group 2] | [e.g., Draw and status multiplier] | [e.g., Slow setup] | [Card Name] |
| [Group 3] | [e.g., Position manipulation] | [e.g., Field-dependent] | [Card Name] |

## 3. R — Resources (Resources and Economy)

- **Selected Resource Model:** [Lands / Separate Deck / Permanent Ink / Pitch / Shared Gauge / Distributed / Weight / Stamina]
- **Price Tag (Currency):** [Mana / Energy / Gold / Vault]
- **Terms and Conditions (Non-Monetary Constraints):** [Discard / Sacrifice / Injury / Position]
- **Two-Rotation Starter Deck:** [10 cards / 5 draws or 8 cards / 4 draws]
- **End-of-Turn Hand Rule:** [Discard all (high deck churn) / Special retention mechanic]
- **Market Stagnation Solution and POI:** [Cheap bridge card + refresh + high-target “Disneyland Castle” card]
- **Universal Fallback Action (if hybrid):** [Any card can be played as one basic action]

## 4. D — Deployment (Deployment, Zones, and State Machine)

- **Zones:** [Draw Pile, Hand, Play Area / Floors, Discard / Graveyard, Exile / Burned Cards]
- **Visual Flow (Show, Don't Tell):** [Layout that shows future turns or threats on the board]
- **Turn / Phase / Round State Machine:**
  1. Start Phase (start effects, draw, resource refresh)
  2. Main Phase (limited actions / as many as resources allow)
  3. Combat / Resolution Phase
  4. End Phase (discard, update clock/threat counter)

## 5. S — Struggle (Interaction, Combat, and Tempo)

- **Attack and Blocking Model:** [Attack the player + allow blocking / Direct unit attacks / Automatic floor combat]
- **Damage Order:** [Simultaneous / Attacker first / One-way]
- **Responses and Stack/Chain:** [None / LIFO stack / Chain]
- **Bluffing and Counterplay:** [Situational, costly counters; no universal turn-zero hand traps]
- **80/20 Pacing and Encounter Balance:**
  -  Combat / Non-Combat Ratio: [80% / 20%]
  - Special Rooms per Floor: [2–6] + Secret Room (free reward)
  - Recovery Buffer and Archetype Counter-Bosses: [Details]

## 6. Visual Hierarchy, Biome Palette, and MVP Threshold

- **Top-Left Card Information (Fanning Test):** [Cost + Type Icon]
- **Biome Color Coding:** [Biome 1 Palette | Biome 2 Palette | Biome 3 Palette]
- **MVP Gate:** [CSV with 10–15 different cards + written core rules + 15-minute PoC test]
