# Card UI/UX, Readability, Balatro Game Feel, and Micro-VFX

This reference covers the gold and silver rules of card layout and text design, biome color coding, Balatro-feel architecture for Unity/2D card engines, and low-budget micro-VFX recipes.

## Five Golden Rules of Card Design and Silver Rules

1. **Golden Rule 1 — Never Hide Critical Information (Hand/Table Overlap Test):**
   - When cards fan out in a hand, **the top-left corner stays visible and the top-right corner gets covered**. Put critical comparison data (such as cost) in the top-left (*Magic* gets away with a top-right cost only because of legacy convention).
   - On stacked cards on the table, keep type/attribute icons referenced by other cards visible; one-time information needed only at purchase, such as cost, can be obscured.
2. **Golden Rule 2 — Visual Hierarchy and Eye Flow:**
   - Order elements by importance through position (top/foreground = primary) and size (*Arkham Horror*: name and three main stats at the top, then bold text, effect text in the middle, small icons and card type at the bottom).
   - Hide rarely needed meta-information without distracting from the card (*Everdell* uses wooden notches to show the number of copies in the deck).
3. **Golden Rule 3 — Reading Distance and “Say More with Less”:**
   - Design margins/padding, line spacing, whitespace, and viewing distance together (8 pt text on a card meant to be read from across a table is an instant rejection).
   - When eight cards are face-up on the table at once, long text turns the game into a book; cut it ruthlessly.
4. **Golden Rule 4 — Turn Repeated Phrases into Icons:**
   - Convert repeated patterns across cards (“gain one power piece,” “increase combat value”) into standard icons; this shortens text and speeds up scanning.
5. **Golden Rule 5 — Art at the Center:**
   - Even when the illustration does not contribute mechanically, it occupies the card's largest area; it is the hook that draws players in and the glue that unifies the UI. Make it a focal point without compromising functionality.
- **Silver Rules:**
  - Choose a color-blind-friendly palette.
  - Use a high-contrast background behind text and a readable font.
  - **Keep the rules on the card:** Fit a special rule that affects only a few cards on the card itself, or remove those cards.

## Reducing Cognitive Load, Keywords, and Atmosphere

- **Flavor shorthand (visual storytelling):** Connect complex rules text to a short story and illustration (*Magic*'s *Alpine Houndmaster*: instead of eight lines of rules, use the story “the dog trainer finds dogs in the deck and gets stronger when attacking with them,” and show those two dogs directly in the art).
- **Keywords grounded in real-world analogies (Magic DO):** Choose instantly intuitive terms such as *Flying*, *First Strike*, and *Trample*; avoid abstract terms such as *Energy*. Keep reminder text on low-rarity/new-player cards, then remove it at high rarity to make room for new mechanics.
- **Biome color coding:** Turn-based deckbuilder players may look at the same screen for minutes, so floors and biomes need clearly distinct palettes (*Peglin* succeeds; *Astrea* has high-quality art, but similar biome colors weaken the sense of adventure).
- **Story-driven tutorial and digital polish (Hearthstone DO):** Effects that make rules feel dramatic (*Jaraxxus*) are a core design tool. A tutorial should be as enjoyable as a real match and introduce characters rather than recite dry rules.

## Balatro-Feel 2D/UI Card Engine Architecture

Reference repository: `https://github.com/mixandjam/balatro-feel` (Unity + DOTween)

1. **Container -> Slot -> BaseCard hierarchy and drag-swap:**
   - Three-layer hierarchy: `Container` > fixed `Slot` objects > `BaseCard`.
   - When dragging ends, `localPosition = 0` returns the card to its slot.
   - Each frame, `Container` compares the dragged card's X position with its neighbors; after a threshold is crossed, swap the two cards' parent slots and reset the non-dragged card's position.
   - Selection (`select`): move the card upward on the Y axis in the `OnPointerUp` event.
2. **Strict separation of logic and visuals (required pattern):**
   - While `BaseCard`, which holds interaction/slot math, teleports instantly, a separately generated `Visual` prefab follows `BaseCard` each frame using interpolation (`lerp`) and tilts slightly in the direction of movement.
3. **Event-driven micro-animations and fake-perspective shadow:**
   - The `Visual` script listens for `BaseCard` events and triggers DOTween: a light hover shake when the pointer enters and a position punch when selected.
   - Three visual tricks work together while dragging: scale up the card, force its `sortingOrder` to the top, and shift a separate shadow visual down on the Y axis to suggest the card lifting off the table.
4. **3D idle sway and mouse tilt on an isolated child object:**
   - Add an extra child object that handles rotation without affecting the main transform.
   - While idle, use `sin` on X and `cos` on Y for a subtle circular sway; on hover, dynamically tilt in 3D based on the mouse's distance from the card center.
5. **Curved hand fanning with AnimationCurve:**
   - Automatically calculate both Y-position offset and Z-axis tilt using an `AnimationCurve` based on the card's order in the hand.
6. **Rotation-sensitive card-edition shaders:**
   - *Polychrome:* Generate spiral UVs with a `Twirl` node and add them to the `Hue` offset; bind the card's live 3D rotation to the `Twirl` offset so the color reflection shifts dynamically as the card tilts.
   - *Negative:* Invert the base texture colors; isolate the character illustration with a separate color mask to concentrate the `Twirl` sheen on the art.
7. **Atmospheric finishing touches:**
   - A moving background shader distorted with `Noise + Twirl`, subtle camera sway using Cinemachine noise, and a post-processing + CRT scanline layer on top.

## Low-Budget Micro-VFX Recipes (60 FPS Reference)

Scale effects by impact: a common card stays quiet so a finisher has room to be loud. Each effect gets one focal point, a short fade, and never covers cost, attack or health numbers. General rules and an audit script are in [vfx-readability](https://github.com/mulosbron/game-experience-engineering-toolkit/blob/main/references/vfx-readability.md).

- **Damage feedback (*UnderMine*):** The character sprite flashes white for **1 frame** + the screen edges glow red for **2 frames**.
- **Melee hit feel (*Enter the Gungeon* — *Casey*):** The weapon extends for **1 frame**; a bright white circle stays fixed at the contact point for **5 frames**, then breaks apart and disperses over the next **4 frames**.
- **Atmosphere as compensation (*Cult of the Lamb*):** A strong visual identity, thematic contrast, and impactful music can cover for mechanical flaws to a large extent.
