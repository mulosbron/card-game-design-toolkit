extends RefCounted
## Battle-scoped card piles for a Godot 4 deckbuilder. No nodes, no visuals.
## Copy into a project, then add `class_name BattleDeck` if you want a global name.
##
## The run deck is an Array of Card. A battle copies each Card, so temporary
## changes (cost_modifier) never reach the run deck. The CardData resource in
## `data` is shared and must be treated as read-only.


class Card extends RefCounted:
	var id: int
	var data: Resource
	var upgrade_level := 0
	var cost_modifier := 0  # Battle only. Never save this.

	func _init(card_id: int, card_data: Resource, level := 0) -> void:
		id = card_id
		data = card_data
		upgrade_level = level

	func copy_for_battle() -> Card:
		return Card.new(id, data, upgrade_level)


# The end of each array is the top of the pile: pop_back() does not shift items.
var draw_pile: Array[Card] = []
var hand: Array[Card] = []
var discard_pile: Array[Card] = []
var exhaust_pile: Array[Card] = []
var hand_limit := 10

var _rng := RandomNumberGenerator.new()


func _init(run_deck: Array[Card], battle_seed: int) -> void:
	_rng.seed = battle_seed
	for card in run_deck:
		draw_pile.append(card.copy_for_battle())
	_shuffle(draw_pile)


## Returns the cards actually drawn. May be fewer than `count`.
func draw(count: int) -> Array[Card]:
	var drawn: Array[Card] = []
	while drawn.size() < count and hand.size() < hand_limit:
		if draw_pile.is_empty():
			if discard_pile.is_empty():
				break
			draw_pile.append_array(discard_pile)
			discard_pile.clear()
			_shuffle(draw_pile)
		var card: Card = draw_pile.pop_back()
		hand.append(card)
		drawn.append(card)
	return drawn


## Moves a card out of the hand. Returns false if it was not there, which also
## rejects a second play of the same card while its animation is running.
func leave_hand(card: Card, exhaust := false) -> bool:
	var index := hand.find(card)
	if index == -1:
		return false
	hand.remove_at(index)
	(exhaust_pile if exhaust else discard_pile).append(card)
	return true


func discard_hand() -> void:
	discard_pile.append_array(hand)
	hand.clear()


func put_on_top(card: Card) -> void:
	draw_pile.push_back(card)


func peek_top() -> Card:
	return null if draw_pile.is_empty() else draw_pile.back()


# Array.shuffle() uses the global generator, so a run seed could not replay it.
func _shuffle(pile: Array[Card]) -> void:
	for i in range(pile.size() - 1, 0, -1):
		var j := _rng.randi_range(0, i)
		var swapped := pile[i]
		pile[i] = pile[j]
		pile[j] = swapped
