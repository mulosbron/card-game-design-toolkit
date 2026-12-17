# 04 — Resource Systems, Deck Economy, and Balancing Levers

This reference summarizes the psychological and mathematical functions of resource systems, six proven resource models, deck churn principles, market economies, and balancing tools.

## 1. The Core Axiom of a Resource System: Productive Resistance

- A resource system should not obstruct the player; it should create meaningful distance and escalation between the player and the win condition.
- It reframes the central question from *“What is the strongest card in my hand?”* to *“What can I accomplish with what I have right now?”*
- **Separate resource from identity (Magic DON'T):** Magic's land system handles both resource accumulation and color identity. Simply “making every card playable as a land to patch mana screw” narrows the design space. Separate resource constraints from gameplay identity (such as *Flesh and Blood*'s Go Again) and tailor them to the theme.

## 2. Six-Model Resource System Selection Matrix (Trade-Off Rule)

There is no perfect resource system because consistency, flexibility, and low cognitive load conflict with one another. Choose based on the kind of tension you want:

| Intended Tension | Model / Game | Mechanism | Strength | Main Risk |
| :--- | :--- | :--- | :--- | :--- |
| **Uncertainty and deck ratios** | **Lands** (*Magic: The Gathering*) | Resource cards are shuffled into the main deck. | Deckbuilding ratios, mulligans, and every draw carry high tension. | Mana screw (too few resources) and mana flood (too many). |
| **Resource allocation and tempo** | **Separate Deck / Don!!** (*One Piece*) | A fixed 10-card resource deck, separate from the main deck. | Eliminates screw/flood; creates a consistent tempo curve. | Moves the tension to allocation (play a unit vs. an effect vs. extra power). |
| **Sacrificing long-term plans** | **Permanent Ink** (*Lorcana*) | Playable cards become permanent face-down resources; some cannot be converted (uninkable). | Solves dead-card problems; creates the dilemma “which future are you giving up?” | Regret over burning cards and balancing the uninkable ratio. |
| **Role conflict within the hand** | **Pitch / Recycling** (*Flesh & Blood*) | Cards are worth 1–3 resources; after being spent, they go to the bottom of the deck at turn end. | Attack, defense, and resources compete for space in one small hand; the deck's bottom order becomes a late-game strategy. | High cognitive load. |
| **Direct competition with the opponent** | **Shared Memory Gauge** (*Digimon*) | A shared counter between two players; crossing zero ends the turn, and overspending gives the opponent resources. | Freedom to overspend and the ability to choke the opponent's memory. | Adapting it to single-player/PvE games requires extra rules. |
| **Explosive combos and archetype economies** | **Distributed Conditions** (*Yu-Gi-Oh!*) | No mana bar; costs are paid through sacrifice, graveyard, discarding, life points, or banishment. | Each archetype builds explosive combos with its own internal economy. | No universal tempo curve; complexity, power creep, and first-turn OTK risk are very high. |

## 3. Deck Construction vs. Deckbuilder and Deck Churn

- **Two-cycle starter-deck rule:** A standard starter deck has 10 cards and a hand size of 5 (the entire deck is guaranteed to be seen in the first two turns; newly acquired cards are shuffled in on turn three). If card text is complex, reduce cognitive load with 8 cards / 4 draws while preserving the two-rotation rule.
- **“Blank slate” starter deck:** Build starter cards from basic actions (e.g., gold + damage) and keep them intentionally weak/simple. The genre's central pleasure is the contrast between a weak start and building a powerful engine.
- **Where purchased cards go (tempo tuning):** The discard pile (standard), the top of the draw pile (fast feedback), or directly into the hand (immediate effect).
- **Anti-pattern: removing end-of-turn hand discard (*Arcane Path*):** Keeping unplayed cards in hand while drawing only one card per turn removes the opportunity cost of “which good card should I give up?” It also reduces the chance of seeing newly acquired reward cards to around 10% in short fights (e.g., five turns), making deckbuilding feel pointless.

## 4. Deck Bloat, Meta-Resources, and Market Economy

- **Deck bloat, removal, and upgrades:** As the deck grows, the odds of drawing key combo pieces fall. Paying a resource to remove a card creates a choice between a “small, consistent deck” and a “large, versatile deck”; upgrades deepen investment in standout cards.
- **Meta-resource tension (*Slay the Spire*):** Tie run-persistent resources such as health and money to campfire choices (heal for safety vs. upgrade a card for power at risk) to support different skill levels at once.
- **Win conditions that clog the deck (*Dominion*):** Victory-point cards do nothing during a fight/turn and clog the deck. Players must build an engine, then pivot to victory cards at exactly the right time (the pivot/tempo dilemma).
- **Three mechanics that solve market stagnation:**
  1. An always-available, cheap bridge card (*Hero Realms* — *Fire Gem*).
  2. A paid market-refresh action (*Rise of Babel*: 1 gold).
  3. A one-use, game-wide refresh token (*Dune: Imperium*).
- **“Disneyland Castle” principle (POI):** Keep a high-cost target card visible in the market even when players cannot afford it early (*Dune: Imperium*'s 10-cost card) to give them a long-term compass.
- **Color/group identity and constraints:** Give groups clear mechanical identities (e.g., Red = sacrifice/thinning, Green = draw/healing, Blue = deck-top manipulation) and prevent players from using every strategy at once to preserve replayability.
- **Universal fallback action / anti-brick (*Mage Knight*):** In heavy hybrid deckbuilders, let any card be played as a low-value basic action to prevent a dead hand from locking the player out.

## 5. Power Budget, Counterplay, and Four Balancing Levers

- **Leave room to grow (Pokemon DO):** Do not launch the game at “Mach 10” and maximum power. Leave a multi-turn win buffer (six Prize cards + risky EX cards worth two Prizes) and room for future sets to grow.
- **Anti-pattern: universal hand traps (*Yu-Gi-Oh!* DON'T):** Generic counter cards that cancel every strategy on turn zero (*Ash Blossom*) amplify opening-hand luck and first-turn advantage. Counters should be situational and impose a real cost when used against ordinary opponents (e.g., *Force of Will*'s card disadvantage).
- **Feel-focused playtest balancing and four levers:** The goal is not pure mathematical equality; remove dominant single strategies and cards that are always picked or never picked. Four levers:
  1. Change the card's cost.
  2. Adjust its numbers.
  3. Broaden or narrow its synergy coverage.
  4. Change the ability itself.
