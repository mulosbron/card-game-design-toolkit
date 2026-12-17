# 03 — Card Pool Audits, Synergy Taxonomy, and Rarity Economy

This reference covers the principles for designing a card pool that delivers the satisfaction of “breaking the game,” balancing synergy types, and turning rarity into a consistency engine.

## 1. The Card Pool Evaluation Trio and the “Break the Game” Reward

Audit every card pool against three criteria: **Identity**, **Synergy**, and **Strategy**.

- **Dependency engine:** Players combine random pieces into “ridiculous but functional, game-breaking” combos and feel clever (for example, reducing the cost of an expensive card in *Monster Train*, then copying it and building the entire deck around it).
- **Planned fragility and implicit discovery:** Developers deliberately place these powerful interactions without spelling them out in the card text. The psychological reward comes from discovering the connection oneself (“I outsmarted the developer”).

## 2. Card Identity and the “Strictly Better” Anti-Pattern

- Even cards with the same basic role should differ through side effects and constraints (*SteamWorld Quest* free attack cards: one lowers spell power, one draws a card next turn, and one deals high damage at the cost of burning).
- **Reject “strictly better” cards:** A numerically upgraded version of a basic card (such as *Leap* in *Slay the Spire*) may be powerful, but it is dull and easy to skip because it has no mechanical identity. Reject cards that offer only a raw stat increase.
- **Anti-pattern: flat power with no synergy hooks:** *Judgment* in *Slay the Spire* (kills anything below 30 HP in one hit) is dull because it plays the same in every deck. Weaker cards that open unpredictable synergy opportunities (*Foreign Influence*) create excitement.
- **Lenticular design (Mark Rosewater):** Twenty independent cards offer twenty rules and twenty strategies; ten interacting cards produce one hundred strategies at half the learning cost. A good card should look simple and self-explanatory to a new player, while offering experienced players powerful combinations beneath the surface.
- **One-line simplicity and two-card interaction:** Keep cards simple instead of loading each one with rules; let complexity emerge from interactions between two simple cards.

## 3. Synergy Taxonomy Across Two Complementary Axes

### Axis A: Card Pool Architecture (Hard / Soft / Flex)

| Synergy Type | Definition | Example | Pool Share and Risk |
| :--- | :--- | :--- | :--- |
| **Hard Synergy** | Effects directly tied to a specific keyword or tribe. | Murloc, Combo, Bleed. | If there is too much (*Griftlands*), players ignore two-thirds of the cards outside their chosen archetype and deckbuilding becomes a formality. |
| **Soft Synergy** | Indirect interactions that are not explicitly stated and are discovered by the player. | *Dicey Dungeons*: an ability that turns all dice into 6s + a weapon that hits for the sum of the dice. | Should make up the **majority** of the pool; rewards creativity and improvisation. |
| **Flex Synergy (Catalyst)** | Pieces that look weak alone but trigger or stabilize existing synergies. | Deck filtering, putting a card on top of the deck, or *One Step From Eden*'s *Pinch* (deal 1 damage to yourself to trigger a damage-triggered relic). | Acts as glue connecting different archetypes. |

### Axis B: Roguelike Item/Build Layers (Minor / Major / Scripted)

- **Minor synergies:** Stat interactions that increase the efficiency of an existing build without being directly tied to an archetype (attack speed on a poison-triggering weapon, critical damage on a sniper).
- **Major synergies:** The key pieces that define an archetype. **Backpack Hero anti-pattern:** Archetype items should offer at least some standalone value even when they do not fit the current build; otherwise, reward screens disappoint.
- **Scripted synergies:** Hidden or semi-hidden combinations triggered by pairing two specific items (*Enter the Gungeon*: AWP + Scope = 360 Yes Scope; hinted secret pairings in *Dungreed*). They keep discovery rewarding even after hundreds of hours.

## 4. Combinatorial Building Blocks and Three Time Scales

- **Three combinatorial roles:**
  1. *Converters:* Turn one resource into another outcome (*Body Slam* deals damage equal to block).
  2. *Multipliers:* Multiply an existing value (*Entrench* doubles block; *Heavy Blade* uses Strength at 3x/5x).
  3. *Rule-breaking relics:* Bend core rules (remove end-of-turn hand discard, or add a card to your hand whenever a card is consumed).
- **Universal non-card synergy patterns:**
  - *Status-multiplier:* A piece that applies a status + a piece that deals extra damage to targets with that status (*Dead Cells*: freezing bomb + sword that deals 2x damage to frozen targets).
  - *Position-chain:* A piece that moves an enemy + a piece powered by adjacency (*Into the Breach*: hook alignment + electricity that jumps to an adjacent unit).
- **Coverage checklist across three time scales:**
  1. *Per-Turn:* Play order within the same turn (apply Vulnerable before attacking).
  2. *Per-Combat:* Setup over several turns (stack poison and then triple it, or transfer energy).
  3. *Per-Run:* Investments in card/relic choices, card skips, and card removal.

## 5. Rarity Economy (Monster Train Model)

Rarity tiers are not just a power ranking; they are a **probability engine that governs build consistency**. Without rarity (*Wildfrost*), every card has an equal chance to appear, making synergy-building excessively random.

- **Common = Soft Synergy + Early-Game Bridge:** Simple but open to multipliers (*Sword Boomerang*: 3x3 damage; tripling Strength lets it outperform the three-energy rare *Bludgeon*). Cheap, frequent early-game bridges (*Balatro*'s early Jokers) also help players survive the first fights until they build a late-game engine. Give memorable Common cards as much design care as Legendary cards (*Hearthstone* DO).
- **Uncommon = Flex Synergy:** Catalysts that support different strategies.
- **Rare = Hard Synergy / Build-Around:** Extremely powerful but narrow or conditional (*Grand Finale*: deal 50 area damage, but playable only if the draw pile is empty), or iconic signature boss cards that define a deck's identity (*Yu-Gi-Oh!* DO).

## 6. Numerical vs. Mechanical Changes and Setup Cost

- **Number adjustment vs. mechanical adjustment:** Pure numerical upgrades (the *Soulstone Survivors* anti-pattern) do not change gameplay and become repetitive within hours. In number-focused designs, trade-offs (*Brotato*) add decision depth. The most effective architecture combines **core items that add mechanics** (*Voidigo*: bullets ricochet, or punching when reloading) with **a numerical layer that improves those mechanics' parameters**.
- **Power-to-setup ratio:** Powerful combos should demand significant setup. If safe, low-effort cards carry every run (*Wildfrost*'s Frenzy Foxy, or icons that grow by consuming in *Luck be a Landlord*), niche strategies with difficult setup become pointless unless they offer greater rewards.
- **Satisfaction and chain reactions (*Balatro*):** Perfect mathematical balance is not always the best game. A low learning curve and huge chain-scoring bursts (chain events) can maximize player satisfaction.
