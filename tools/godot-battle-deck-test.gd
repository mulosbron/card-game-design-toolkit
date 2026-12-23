extends SceneTree
## Headless checks for godot-battle-deck.gd. Copy both files into a Godot 4 project:
##   godot --headless --path <project> --script res://godot-battle-deck-test.gd

const BattleDeck := preload("godot-battle-deck.gd")

var _failures := 0


func _initialize() -> void:
	var run_deck: Array[BattleDeck.Card] = []
	for i in 12:
		run_deck.append(BattleDeck.Card.new(i, Resource.new()))

	var a := BattleDeck.new(run_deck, 42)
	var b := BattleDeck.new(run_deck, 42)
	var c := BattleDeck.new(run_deck, 43)
	check("same seed gives the same order", ids(a.draw_pile) == ids(b.draw_pile))
	check("another seed gives another order", ids(a.draw_pile) != ids(c.draw_pile))

	var top := a.peek_top()
	var drawn := a.draw(5)
	check("draw takes from the top", drawn[0] == top and drawn.size() == 5)

	drawn[0].cost_modifier = -1
	check("battle changes stay out of the run deck",
			run_deck.all(func(card): return card.cost_modifier == 0))

	check("a card leaves the hand once", a.leave_hand(drawn[0]))
	check("a second play is rejected", not a.leave_hand(drawn[0]))
	check("exhaust leaves the cycle", a.leave_hand(drawn[1], true) and a.exhaust_pile.size() == 1)
	a.discard_hand()

	check("an empty draw pile reshuffles the discard pile",
			a.draw(9).size() == 9 and a.discard_pile.is_empty())
	check("the hand limit stops drawing", a.draw(9).size() == 1 and a.hand.size() == 10)
	a.discard_hand()
	a.hand_limit = 99
	check("empty piles end the draw early", a.draw(50).size() == 11)

	var all := ids(a.draw_pile + a.hand + a.discard_pile + a.exhaust_pile)
	all.sort()
	check("no card is lost or duplicated", all == range(12))

	print("FAILED: %d" % _failures if _failures else "ALL PASSED")
	quit(1 if _failures else 0)


func ids(pile: Array) -> Array:
	return pile.map(func(card): return card.id)


func check(label: String, passed: bool) -> void:
	print(("ok   " if passed else "FAIL ") + label)
	if not passed:
		_failures += 1
