# Godot 4 Card Battle Implementation

Use this when the rules are settled and the game is being built in Godot 4. It covers data, piles, input, hand layout, turn flow, and engine traps. For how a card should look and feel, use `card-ui-ux-and-game-feel.md`.

Source: notes from two Godot tutorial series, Barry's Dev Hell (drag, hand, battle flow) and DeveloperEzra (roguelike deck data). Items marked **Verified** were run headless on Godot 4.7.2; the rest are design guidance.

## Decide Before Writing Code

| Question | Choice | Consequence |
|---|---|---|
| How is a card played? | Drag to a target or the play area (*Slay the Spire*) | Drop resolves to an enemy or a screen zone. No board state. |
| | Place in a slot (*Inscryption*, *Yu-Gi-Oh!*) | Slots own occupancy, accepted card types, and attack order. |
| What is the card's root node? | `Control` | Best when the battle is mostly UI. Containers, tooltips, focus, and gamepad navigation work directly. |
| | `Node2D` + `Area2D` | Best when cards share a world with 2D units, physics, or a camera. Needs the picking code below. |
| Is a run replayable from a seed? | Yes | Every shuffle and random effect uses a run-owned `RandomNumberGenerator`. |

Pick one root type and keep it. Mixing them causes most input and layout bugs.

## Four Layers

1. **Card definition:** `CardData extends Resource`. Shared and read-only at runtime.
2. **Card instance:** one owned copy, with an `id`, upgrade level, and battle-only modifiers. Two copies of *Strike* are two instances of one definition.
3. **Piles and rules:** plain `RefCounted` objects. They never reference a node, so they can be tested headless.
4. **Card view:** `Card.tscn`. Reads an instance, shows it, and emits signals. Destroying a view never loses game state.

```gdscript
class_name CardData extends Resource

@export var id: StringName
@export var display_name: String
@export var cost: int
@export_multiline var rules_text: String
@export var art: Texture2D
@export var effects: Array[CardEffect]
```

Keep the master CSV as the source of truth. Generate `CardData` files from it with an import script, using the `id` from `tools/card-schema.json`. Do not maintain the same numbers by hand in both places.

## Run Deck and Battle Piles

- **Run deck:** the cards the player owns. Permanent upgrades and removals happen here, by instance `id`.
- **Battle piles:** draw, hand, discard, and exhaust. Built from copies when a battle starts and thrown away when it ends.

`tools/godot-battle-deck.gd` implements this with a seeded shuffle, automatic discard reshuffle, and a hand limit. `tools/godot-battle-deck-test.gd` checks it headless (**Verified**).

Treat the end of the array as the top of the pile. `pop_back()` does not shift the remaining items; `pop_front()` does.

## Effects

Give each effect its own small class instead of growing one `match` block. Effects hold parameters, not battle state.

```gdscript
class_name CardEffect extends Resource

func apply(_battle: BattleState, _source: BattleCard, _target: Combatant) -> void:
	pass
```

```gdscript
class_name DamageEffect extends CardEffect

@export var amount := 6

func apply(battle: BattleState, _source: BattleCard, target: Combatant) -> void:
	battle.deal_damage(target, amount)
```

- `BattleState`, `BattleCard`, and `Combatant` stand for the project's own types.
- Use `Resource` when designers set values in the Inspector. Use `RefCounted` when effects are built only in code.
- For relics and lasting powers, have the battle announce events such as `card_played`, `turn_ended`, and `damage_dealt`. Each listener subscribes only to the events it needs.
- Keep "once per turn" counters in the battle's own state and reset them at turn start. A counter stored on a shared `Resource` leaks into every copy of that card.

## Input: One Owner

One input controller decides what is under the pointer. Cards do not process their own clicks. The same pick function must serve hover, press, and drop, so they cannot disagree.

```gdscript
# Bit values of the physics layers named in Project Settings.
const LAYER_CARD := 1 << 0
const LAYER_TARGET := 1 << 1

func pick(point: Vector2, mask: int) -> Area2D:
	var query := PhysicsPointQueryParameters2D.new()
	query.position = point
	query.collision_mask = mask
	query.collide_with_areas = true
	var best: Area2D = null
	for hit in get_world_2d().direct_space_state.intersect_point(query):
		var area := hit.collider as Area2D
		if area and (best == null or draws_above(area.owner, best.owner)):
			best = area
	return best

# Assumes card views share one parent.
func draws_above(a: Node2D, b: Node2D) -> bool:
	if a.z_index != b.z_index:
		return a.z_index > b.z_index
	return a.get_index() > b.get_index()
```

- Query results are not sorted by draw order. Compare `z_index`, then tree order for ties.
- Compare the `z_index` of the card root. The `Area2D` child has its own value, usually 0.
- While dragging, pick with `LAYER_TARGET` only, so the dragged card does not block its own drop.
- Clamp the dragged position to the viewport. Store the grab offset so the card does not jump to the pointer.
- Handle release anywhere, plus right-click and focus loss, as a cancel. Otherwise a card can stay stuck to the pointer.
- On pointer motion, call `pick()` and compare with the current hover. This avoids relying on the order of `mouse_exited` and `mouse_entered` between overlapping cards.

With `Control` cards, use `_gui_input`, `mouse_filter`, and Godot's drag-and-drop callbacks instead of physics queries.

## Hand Layout

The hand computes a rest pose for every card from its index and the card count. Nothing else sets a rest pose.

1. Reduce spacing as the hand grows: `spacing = min(max_spacing, available_width / max(count - 1, 1))`.
2. Center it: `x = center_x + (index - (count - 1) / 2.0) * spacing`.
3. Set `z_index = index`. Hovered and dragged cards use a fixed value above the hand limit.
4. Tween to the rest pose after every draw, play, cancel, or reorder.

An invalid drop needs no special case: clear the drag state and lay out the hand again.

Keep one movement tween per card and kill it before starting another:

```gdscript
func move_to(pose: Vector2, size: Vector2, seconds := 0.15) -> void:
	if _move and _move.is_valid():
		_move.kill()
	_move = create_tween().set_parallel(true)
	_move.tween_property(self, "position", pose, seconds)
	_move.tween_property(self, "scale", size, seconds)
```

**Flip:** tween `scale.x` to near 0, swap the visible face, then tween back. Toggle `visible` on the front and back nodes at the midpoint; this also hides the text without a separate fade. Run the flip on a child node so it does not fight the hover scale on the root.

## Playing a Card

Keep this order. Rules resolve first and the view follows.

1. Check phase, cost, and target. If any fails, return the card to the hand.
2. Pay the cost and remove the card from the hand pile. If removal fails, stop: the card was already played.
3. Apply effects in order and stop if the battle ends.
4. Animate the view to the discard or exhaust pile, then free it.

## Turn Flow

Use an explicit phase such as `PLAYER`, `RESOLVING`, `ENEMY`, or `ENDED`, and accept player input only in `PLAYER`. One phase is easier to keep correct than several `inputs_disabled` flags.

```gdscript
func run_enemy_turn() -> void:
	phase = Phase.ENEMY
	for enemy in enemies.duplicate():
		if enemy.is_dead():
			continue
		await enemy.act(self)
		if phase == Phase.ENDED:
			return
	start_player_turn()
```

Check state again after every `await`. The battle can end, or a target can be freed, while an animation plays. Let animations report completion instead of matching a hard-coded timer, and support a fast mode.

## Deck Viewer

- Build new views from the pile's instances. One node cannot have two parents, so never move the hand's cards into the viewer.
- `Control` cards go straight into a `GridContainer` or `HFlowContainer` inside a `ScrollContainer`.
- Containers ignore `Node2D` children. Wrap each one in a `Control` with a `custom_minimum_size`.
- Sort the draw pile view, or label it as unordered. Showing the real order reveals the next draw.

## Engine Traps

| Trap | What happens | Do this |
|---|---|---|
| Layer number used as a mask (**Verified**) | Inspector layers 1, 2, 3, 4 have the values 1, 2, 4, 8. A mask of 3 means layers 1 and 2. | Write masks as `1 << (layer - 1)`. |
| Areas missing from a point query (**Verified**) | `collide_with_areas` is off by default, so the query finds nothing. | Turn it on. |
| `CardView.new()` for a scene | Only the script is created. Child nodes from the `.tscn` do not exist. | Use `preload("res://.../card.tscn").instantiate()`. |
| Setter runs before the node is ready (**Verified**) | `@onready` children are still `null`. | Store the value, then refresh from both the setter (if `is_node_ready()`) and `_ready()`. |
| `await ready` inside a setter (**Verified**) | The caller continues before the view is updated. If the node never enters the tree, the update never runs. | Prefer the store and refresh pattern above. |
| `Resource.duplicate()` (**Verified**) | A shallow copy shares its arrays with the original. | Keep definitions read-only and put changes in the card instance. If a copy is required, use `duplicate(true)`. |
| Erasing from an array while iterating it (**Verified**) | The next item is skipped. | Iterate over `array.duplicate()`, or collect removals first. |
| Two properties on one tween (**Verified**) | They run one after the other. | Use `set_parallel(true)`. |
| `Array.shuffle()` in a seeded run | It uses the global generator, so other random calls change the result. | Shuffle with the run's own generator. |
| Long `get_parent().get_parent()` chains | Moving one node breaks the lookup. | Send signals up and pass references down. Use an Autoload for run-wide state, not for battle objects. |
| Dragged card lags behind the pointer | Usually a tween or smoothing still acting on the card. V-Sync adds some delay too. | Kill the movement tween on grab and set the position directly. Turn V-Sync off only to diagnose. |

## Build Order

Finish each step before starting the next.

| Step | Done when |
|---|---|
| Data and piles | The headless test passes with no scene in the project. |
| Card view and input | Overlapping cards pick correctly, and every cancel path returns the card. |
| Hand and draw | The hand stays readable from 1 card to the hand limit. |
| Effects and turns | A full battle can be won and lost, and a card cannot be played twice. |
| Viewer and debug tools | Piles can be inspected. Debug builds can add a card, set energy, and replay a seed. |

Guard debug tools with `OS.is_debug_build()` so they do not ship.
