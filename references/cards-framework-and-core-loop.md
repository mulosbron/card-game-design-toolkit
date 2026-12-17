# 01 — C.A.R.D.S. Framework, Core Loop, and Concept Validation

This reference covers the core principles for building a card game or roguelike deckbuilder's basic architecture and validating its structural integrity without falling into the clone trap.

## 1. The C.A.R.D.S. Five-Layer Card Game Design Framework

To manage complex card-game systems without losing coherence, divide the design into five modular layers. They do not have to be completed in order; expect to move back and forth between them:

1. **C — Collection and Distribution:**
   - **Randomized distribution:** TCG booster packs, or unique preconstructed decks in the style of KeyForge.
   - **Fixed distribution:** Starter decks, or fixed-box LCG/expandable products.
   - **Digital deckbuilder equivalents:** Reward pools, meta-progression unlock schedules, set rotation, rarity tiers, collectible chase/foil cards, and DLC/expansion plans.
2. **A — Aim and Win Condition:**
   - Introduce the win condition before the rules. Until players know the goal, the other rules lack context.
   - **Two-part win-condition taxonomy:**
     - *Value to Defend:* A counter that causes a loss when it reaches zero (player health, a leader/base card on the board, or running out of cards / deck-out).
     - *Value to Obtain:* A counter that starts at zero and climbs toward a target (victory points).
   - **Strategic variance:** Different paths to the goal (factions, colors, archetypes, and aggro/combo/control/midrange axes) create variety between matches.
3. **R — Resources:**
   - **Price tag:** Currencies such as mana, gold, and energy.
   - **Terms and conditions:** Non-monetary constraints such as discarding or sacrificing cards, burning cards from the deck (mill), removing cards from the graveyard, or controlling a specific card type.
   - **Hidden primary resource:** The number of cards drawn at the start of a turn is itself a primary resource.
   - Manage the cost-to-power budget here and prevent power creep.
4. **D — Deployment and Flow:**
   - **Where (zones):** Deck, discard/graveyard, hand, play area, exile, and card-specific extra zones.
   - **When (turns, phases, rounds):** Define the action limit within a turn (one action, limited actions, or as many actions as resources allow); the phase sequence (start, main, combat, end; single or split); and the round structure. In a round, players take one action at a time, and when both pass, the game naturally refreshes cards, resources, and ready states.
5. **S — Struggle and Interaction:**
   - To keep the game from feeling like single-player solitaire, make four essential rules decisions:
     1. *Attack and blocking model:* Can players attack the opponent directly and allow them to block, or attack individual units on the field (or only exhausted/tapped units)?
     2. *Damage resolution order:* Is damage simultaneous? Does the attacker strike first and the defender retaliate if it survives? Or does only the attacker deal damage?
     3. *Responses and the stack/chain:* Define windows for responding immediately to an opponent's move and the exact resolution order for overlapping effects.
     4. *Bluffing potential:* Enable mind games through hidden information or the possibility of an instant response.

## 2. Core Mechanic Formula and Supporting Alignment

- **Formula:** `Core Mechanic = Core Action + Core Purpose + Interesting Decision`.
- The win condition should be the ultimate fulfillment of the core purpose (in Magic: attack + deal damage = win by dealing 20 damage).
- If the dilemma dies, the game dies: attacking with a creature in Magic leaves it vulnerable (if every creature had Vigilance, that decision would disappear; tap-activated abilities deepen the tension).
- **Supporting-mechanic filter:** Every added secondary mechanic (Flying, Trample, double blocking, power/toughness) must directly support or expand the core loop. Reject mechanics that do not serve it.
- **Double-spell reward:** The resource system forces painful choices (build the board or remove a threat). Reaching enough resources to make two plays in one turn is a core payoff for overcoming that constraint.
- **Asymmetric core loop (Netrunner model):** Card games do not have to revolve around reducing health. The Runner infiltrates servers (runs) to steal agenda points; the Corporation can bluff by defending an empty server or reinforce it.

## 3. The Clone Trap and the Essential Core Gimmick

- Because deckbuilders lack physics and real-time control and are fundamentally based on text and numbers, a new story, visual style, or large card pool alone cannot keep a game from becoming a *Slay the Spire* clone.
- **Weak core gimmick:** *Deck of Ashes* (spend health to return cards from the graveyard) does not structurally transform the experience.
- **Strong structural core gimmicks:** *Arcanium* (three characters + board positioning), *Roguebook* (two-character positioning), *Monster Train* (three-floor auto-battles), and *Across the Obelisk* (four separate turns). These gimmicks can make the exact same *Cleave* card feel like a completely different experience.
- **Brand/theme stripping test (Pokemon DON'T):** A recognizable IP or striking art can draw players in. But if the mechanics cannot stand on their own once the theme and visuals are stripped away, the cards become mere collector tokens.

## 4. Mechanism vs. Mechanics and the Structural Impact Gate

- **Gear principle:** An individual rule is a *mechanism*; *mechanics* are the overall relationships created when parts interlock. A single gear is not a mechanism in action until it turns with other gears.
- **A new puzzle on a familiar foundation:** Players enjoy solving a new possibility space on a familiar foundation, not rebuilding the five-card draw-and-play framework from scratch. New classes should offer fundamentally different system rules rather than just “+1 attack” (*Slay the Spire* classes, *Roguebook* two-character interaction).
- **Structural Impact Gate:** Run every experimental rule through this filter:
  > *“Does this change strengthen or weaken the connection between long-term deckbuilding decisions and turn-by-turn card-play piloting?”*
- **Card-independent pool-builder abstraction:** The genre is not inherently about cards; it is about managing action pieces collected over a run in a turn-based pool (dice in *Astrea*, orbs in *Peglin*, a backpack grid in *Backpack Hero*). Abstract the data model as `ActionUnit / PoolItem` rather than `Card`.
