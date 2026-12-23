extends RefCounted
## Small, fully serializable Park-Miller RNG used for deterministic Windforge runs.
## The state always lives in [1, MODULUS - 1] and fits safely in JSON integers.

const MODULUS: int = 2147483647
const MULTIPLIER: int = 48271
const STATE_MAX: int = MODULUS - 1

var state: int = 1


func _init(seed_value: int = 1) -> void:
	seed_state(seed_value)


func seed_state(seed_value: int) -> void:
	var normalized: int = absi(seed_value) % STATE_MAX
	state = normalized + 1


func next_int() -> int:
	state = int((state * MULTIPLIER) % MODULUS)
	return state


# Deliberately not named randf(): GDScript resolves the global randf() built-in
# inside methods unless qualified, which would silently bypass this seeded stream.
func next_float() -> float:
	return float(next_int() - 1) / float(STATE_MAX)


func randf_range(from_value: float, to_value: float) -> float:
	return from_value + (to_value - from_value) * next_float()


func randi_range(from_value: int, to_value: int) -> int:
	if to_value <= from_value:
		return from_value
	return from_value + (next_int() % (to_value - from_value + 1))
