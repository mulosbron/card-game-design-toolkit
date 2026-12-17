# 05 — Roguelike Pacing, Progression Curve, and Encounter Design

This reference defines roguelike/roguelite meta-progression architecture, risk/reward psychology, controlled randomness, room pacing, and a healthy difficulty curve.

## 1. Roguelike vs. Roguelite and Pre-Run Customization

- **Accessibility distinction:** *Roguelites* with permanent stat upgrades (*Hades*) compensate for unlucky runs and appeal to a broader audience; pure *roguelikes* that only unlock new item pools (*Enter the Gungeon*) rely entirely on player mastery.
- **Build order:** Establish the core gameplay first, then layer the roguelike systems on top. If the item pool is rich enough, emergent combinations will arise naturally.
- **Build seeding (break repetition):** Offer pre-run tools to break the monotony of identical openings: weapon/playstyle variants (*Hades* Aspects), items that subtly bend RNG (*Keepsake*), choosing an item/stat token by sacrificing starting health (*Revita*), a starting element + artifact (*Warm Snow*), and customizable difficulty modifiers (*Heat*).
- **Start-to-finish difference test (run variance):** Players should clearly feel the difference between the start and end of a run, and between one run and another. *ScourgeBringer* anti-pattern: starting well-equipped and gaining only one weak passive per floor makes every run feel the same. Keep the start weak and make in-run upgrades impactful.
- **Power cap failure:** In *Signs of the Sojourner*, the deck reaches its power cap in the first third of the game, making the remaining decisions meaningless.
- **Anti-pattern: excessive progression gating:** Gradual unlocks can support 10–30 hours of discovery, but locking core playstyles, starting companions, or essential add-ons behind highly specific or luck-based tasks discourages players.

## 2. Risk/Reward Psychology, 80/20 Pacing, and Controlled Randomness

- **Fair-death psychology:** Cursed items (*Wizard of Legend*'s *Double Trouble*: deal 2x damage, take 2x damage) offer a power fantasy; because the player chose the risk, a resulting death does not feel unfair. Other patterns include entering an elite fight (*Slay the Spire*), carrying a disadvantageous item to a shop to trade it (*Blazing Beaks*), paying health instead of money (*Revita*), and investing in an item that may synergize later (*Isaac*).
- **Critical balancing rule:** Players who avoid every risk should not be able to gain enough power to finish the run.
- **80/20 pacing and staged risk events:** 80% of the content is combat; 20% provides breathing room and opportunities to shape the deck (*Wildfrost*: choose between removing two cards and gaining a new companion; risk-free shops). The most effective event lets players choose their risk level (*Monster Train*'s *Malicka Mutator*: take 0, 1, 2, or 3 bad passives, then earn a powerful artifact for surviving two battles).
- **Controlled randomness — three patterns:**
  1. *Choice-based RNG (Discover):* Choose the option that fits the deck from three random choices.
  2. *Lossless/convertible RNG (*Astrea*):* Even weak or harmful die faces have tactical uses.
  3. *Manipulable target RNG:* Before playing a card that hits a random target or grants energy on a kill, clear other enemies or lower their health to tilt the odds in your favor (*Sword Boomerang*, *Excavation Eruption*).

## 3. Bounded Starting RNG, Difficulty Curve, and Counter-Bosses

- **Trap of unlimited starting RNG (*Wildfrost*):** Generating the essential main character's stats across an excessively wide random range, while providing too few preparation fights before a difficult encounter, makes early bad luck impossible to recover from. **Solution:** Bound the RNG range and require a minimum number of preparation fights.
- **Difficulty roller coaster vs. recovery buffer:** Jumping from trivial fights to an enemy with no counterplay can kill a run. In a healthy curve (*Slay the Spire*), an unfavorable enemy should not end the run outright; it should encourage the player to skip an upgrade and restore health, leaving a recovery window.
- **Permanent injury/death penalties:**
  - *Wildfrost:* A companion that dies in battle returns weakened (nerfed) in the next fight, preventing abuse as a disposable shield (cannon fodder).
  - *Nowhere Prophet:* Cards can be injured and die permanently, creating meaningful long-term management tension.
- **Active card-skip discipline (*Luck be a Landlord*):** In systems that offer cards frequently, skipping around 50% of the offers is essential to avoid diluting the deck. Take general-purpose pieces that work alone early; once the first powerful rare piece appears, quickly steer the deck toward that strategy.
- **Roguelike balance safeguards:** RNG (forces improvisation), permadeath (prevents a broken deck from persisting), and **counter-bosses** that challenge dominant archetypes (such as *Time Eater*, which limits decks that play many Shiv cards).
- **Mechanically distinct classes:** Differentiate classes and leader powers through their core logic, not just their card pools (*Ratropolis*: economy-focused merchant vs. army-focused general; *Slay the Spire*: Orb/Stance/Shiv-Poison).
- **Global artifacts vs. niche charms:** Global artifacts benefit most decks. If unit attachments are too niche, they become dead rewards that effectively weaken the equipped unit when no valid target exists; set a minimum-value requirement.

## 4. Procedural Floors, Room Pacing, and Enemy Encounters

- **Three floor architectures:** One fixed arena (*Brotato*), rooms drawn from a prepared library (*Enter the Gungeon*, *Peglin*), or small chunks/fragments assembled to hide repetition (*Dead Cells*).
- **Fast room pacing:** Use short, quickly cleared rooms for frequent small rewards, with occasional large challenge rooms (*Isaac*). Rooms should have simple cover/traps that builds use differently, not complex puzzles.
- **Simple enemy combinations and the “punching bag” principle:** Enemies with individually simple, readable move patterns (*Gungeon*'s *Shroomer*) create fair chaos when combined in one room. Even on the final floors, include weak **punching-bag enemies** that let players test a newly assembled build and enjoy its power fantasy.
- **Special and secret rooms:** Include **2 to 6** special rooms per floor (shop, luck, event) as consistency anchors. In an economy where everything has a cost, secret rooms are relief points that reward attentive players without risk or payment.

## 5. Live Service and Format Variety (Hearthstone DON'T)

- Once a game grows, staying confined to one standard mode can drive players away through fatigue. Offer alternative modes that preserve the core feel (*Wild*, *Battlegrounds*, *Duels*).
- Conversely, investing too heavily in side modes that do not match the core audience's expectations and rely on heavy monetization (*Mercenaries*) creates substantial sunk cost.
