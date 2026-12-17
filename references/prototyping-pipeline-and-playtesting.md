# 07 — Rapid Prototyping, Data-Driven Production Pipeline, and Playtest Protocol

This reference explains the 15-minute proof-of-concept (PoC) approach to preventing design burnout, the single-source CSV/template pipeline, the MVP transition threshold, and a persona-based playtest protocol.

## 1. The “Most Fun Board State” and Blank-Card Prototyping

- At the very start of design, instead of writing the entire set or creating frames/art, construct **one “most fun moment” in the game** (the ideal board state) and test it immediately on paper or with a simple digital tool.
- **Blank card technique:** Deliberately add a few blank cards to the deck and hand. When you notice something missing during play, invent that card on the spot, write it in pen, and test it immediately.
- **Defer edge cases:** Do not try to solve every edge case in the first prototype; only note rules that deviate from established patterns.

## 2. MVP Completion Threshold and Creative-Block Exit Protocol

- **Milestone gate (MVP threshold):** The concrete requirements for moving to the next stage:
  1. **10 to 15 different card designs**, including risky ideas that push cost and power limits.
  2. Core rules written down.
- **Creative-block exit protocol (“After two attempts, switch to a hack/mod”):**
  - If the gameplay still has not come together after **two attempts** to build an original core mechanic from scratch, stop insisting and adapt a proven design pattern (hack/mod).
  - Getting a playable game onto the table takes priority over imagining a perfect game in your head.

## 3. Single-Source CSV/Template Card Production Pipeline

- **The Photoshop/Canva trap:** Editing cards one by one by hand is not just a waste of time; the growing burden of changes after playtests is a major reason designers abandon projects entirely.
- **The right architecture:**
  1. Separate card data (Google Sheets or local CSV) completely from the visual template.
  2. Give every property its own column header; text/icon zones in the template tool must match the column headers exactly.
  3. If using Google Sheets, connect it to the template tool with a “Publish to web -> CSV” link.
  4. **Golden rule:** Never make edits inside the design tool; make them in the source spreadsheet and pull them in with a single “Refresh CSV” click.
  5. Leave final illustrations until much later in the process; do plenty of playtesting with a readable template during early development.

## 4. 15-Minute Proof of Concept (PoC) and Multi-Export Rules

- **15-minute PoC:** Instead of hand-writing all the text early on, quickly fill a deck with temporary/mock data, get it playable on the table in 15 minutes, and test the core loop by playing every player's turn yourself (*multi-hand solo simulation*).
- **Physical print-and-play:** Always enable **Crop Marks** when exporting to PDF.
- **Digital playtest:** Disable crop marks and export in the target platform's format:
  - *Tabletopia:* A bulk PNG package (the free plan limits you to one game, but you can test different prototypes for free by creating multiple setups under the same game).
  - *Tabletop Simulator:* A native TTS file / card sprite sheet.
  - *Screentop.gg:* A platform-specific package.

## 5. External Tool Ecosystem Reference

- **Data-driven card/component generators:** Dextrous (web-based, two projects on the free plan), Component Studio, and nanDECK (Windows, direct script-based generation).
- **Digital tabletop playtest platforms:** Tabletopia, Tabletop Simulator, Screentop.gg.

## 6. Multi-Seat and First-Game vs. 100th-Game Persona Test

At the prototype table, inspect the board from more than your own perspective: sit in different seats and use both ends of the player spectrum:
- **First-game persona:** *“What does a player seeing this table for the first time feel? Can they understand the win condition and first move in 30 seconds? Is the cognitive load overwhelming?”*
- **100th-game persona:** *“Are there still interesting decisions, synergies to discover, and room to master the game on the 100th play? Has one dominant strategy solved the game?”*
