extends SceneTree
## Deterministic headless acceptance harness for Windforge: Legacy Pulse.
## Extends SceneTree so it can be run directly with:
##   godot --headless --path benches/windforge-godot --script res://tests/run_headless.gd
##
## The script prints one JSON summary line, then exits 0 only when every check passes.

const MainScript = preload("res://main.gd")
const TEST_SEED: int = 48003
const TEMP_SAVE_PATH: String = "res://tests/.tmp_windforge_roundtrip.json"

var _checks: Array = []
var _deterministic_hash: String = ""
var _started_ms: int = 0


func _initialize() -> void:
	_started_ms = Time.get_ticks_msec()
	_run_all_checks()

	var passed_count: int = 0
	for check: Dictionary in _checks:
		if bool(check.get("passed", false)):
			passed_count += 1
	var total_count: int = _checks.size()
	var all_passed: bool = total_count > 0 and passed_count == total_count

	var version_info: Dictionary = Engine.get_version_info()
	var summary: Dictionary = {
		"schema_version": 1,
		"kind": "APGGE_R5_BENCHMARK_B_GODOT_TESTS",
		"godot_version": str(version_info.get("string", "unknown")),
		"seed": TEST_SEED,
		"total": total_count,
		"passed": passed_count,
		"all_passed": all_passed,
		"deterministic_hash": _deterministic_hash,
		"checks": _checks,
		"duration_ms": Time.get_ticks_msec() - _started_ms,
	}
	print(JSON.stringify(summary, "", true))
	quit(0 if all_passed else 1)


func _run_all_checks() -> void:
	_check_boot_scene()
	_check_hud_state()
	_check_gather_ore()
	_check_repair_workshop()
	_check_wave_progression_and_boss()
	_check_lose_and_retry()
	_check_save_load_roundtrip()
	_check_corrupt_save_rejection()
	_check_procedural_meshes()
	_check_deterministic_replay()


func _new_game(seed_value: int):
	var game = MainScript.new()
	game.auto_tick = false
	game.world_seed = seed_value
	root.add_child(game)
	# SceneTree scripts run _initialize() before the root window enters the tree,
	# so _ready() has not fired yet. Trigger it explicitly for synchronous checks.
	if not game._world_built:
		game._ready()
	return game


func _dispose_game(game) -> void:
	if game == null or not is_instance_valid(game):
		return
	var parent: Node = game.get_parent()
	if parent != null:
		parent.remove_child(game)
	game.free()


func _add_check(check_name: String, passed: bool, detail: Dictionary) -> void:
	_checks.append({
		"name": check_name,
		"passed": passed,
		"detail": detail,
	})


func _clear_active_wave(game) -> int:
	var pulse_count: int = 0
	var outer_guard: int = 0
	while game.phase == "playing" and not game.drones.is_empty() and outer_guard < 100:
		outer_guard += 1
		var target: Dictionary = game.drones[0]
		game.set_player_position(target["node"].position)
		var wait_guard: int = 0
		while (game.pulse_cooldown > 0.0001 or game.forge_energy + 0.0001 < 20.0) and wait_guard < 100:
			game.tick(0.05)
			wait_guard += 1
			if game.phase != "playing":
				break
			if not game.drones.is_empty():
				game.set_player_position(game.drones[0]["node"].position)
		if game.phase != "playing":
			break
		game.set_player_position(game.drones[0]["node"].position)
		var result: Dictionary = game.pulse_attack()
		if bool(result.get("ok", false)):
			pulse_count += 1
		else:
			game.tick(0.05)
	return pulse_count


func _check_boot_scene() -> void:
	var game = _new_game(TEST_SEED)
	var stats: Dictionary = game.get_procedural_mesh_stats()
	var ok: bool = true
	ok = ok and game.phase == "playing"
	ok = ok and game.wave == 1
	ok = ok and is_equal_approx(game.workshop_hp, 100.0)
	ok = ok and game.ore == 0
	ok = ok and game.player_node != null and game.player_node is Node3D
	ok = ok and game.workshop_node != null and game.workshop_node is Node3D
	ok = ok and game.forge_core_node != null and game.forge_core_node is Node3D
	ok = ok and game.player_node.name == "Player"
	ok = ok and game.workshop_node.name == "Workshop"
	ok = ok and game.forge_core_node.name == "ForgeCore"
	ok = ok and game.ore_nodes.size() == 6
	ok = ok and game.drones.size() == 2
	ok = ok and int(stats.get("mesh_instance_count", 0)) >= 20
	ok = ok and game.workshop_node.get_node_or_null("Base") is MeshInstance3D
	ok = ok and game.forge_core_node.get_node_or_null("CoreCrystal") is MeshInstance3D
	var detail: Dictionary = {
		"phase": game.phase,
		"wave": game.wave,
		"workshop_hp": game.workshop_hp,
		"ore_nodes": game.ore_nodes.size(),
		"drones": game.drones.size(),
		"mesh_instances": int(stats.get("mesh_instance_count", 0)),
	}
	_add_check("boot_3d_scene", ok, detail)
	_dispose_game(game)


func _check_hud_state() -> void:
	var game = _new_game(TEST_SEED)
	var hud: Dictionary = game.get_hud_state()
	var required: Array = [
		"title", "phase", "wave", "max_waves", "workshop_hp", "workshop_max_hp",
		"ore", "forge_energy", "forge_energy_max", "pulse_ready", "drones_remaining",
		"boss_alive", "is_boss_wave", "boss_defeated", "message", "elapsed_time",
		"player_position",
	]
	var missing: Array = []
	for key: String in required:
		if not hud.has(key):
			missing.append(key)
	var ok: bool = missing.is_empty()
	ok = ok and game.hud_layer != null and game.hud_layer.name == "HUD"
	ok = ok and int(hud.get("wave", -1)) == 1
	ok = ok and int(hud.get("max_waves", -1)) == 3
	ok = ok and str(hud.get("phase", "")) == "playing"
	ok = ok and int(hud.get("drones_remaining", -1)) == 2
	ok = ok and bool(hud.get("pulse_ready", false))
	ok = ok and bool(hud.get("is_boss_wave", true)) == false
	var detail: Dictionary = {
		"missing_keys": missing,
		"hud_layer_present": game.hud_layer != null,
		"wave": int(hud.get("wave", -1)),
		"pulse_ready": bool(hud.get("pulse_ready", false)),
	}
	_add_check("hud_state_data", ok, detail)
	_dispose_game(game)


func _check_gather_ore() -> void:
	var game = _new_game(TEST_SEED)
	game.set_player_position(Vector3(0.0, 0.9, 0.0))
	var far_result: Dictionary = game.gather_nearest_ore()
	var far_rejected: bool = not bool(far_result.get("ok", true))

	var before_ore: int = game.ore
	var before_remaining: int = int(game.ore_nodes[0]["remaining"])
	game.set_player_position(game.ore_nodes[0]["node"].position)
	var result: Dictionary = game.gather_nearest_ore()
	var after_ore: int = game.ore
	var after_remaining: int = int(game.ore_nodes[0]["remaining"])

	var ok: bool = far_rejected
	ok = ok and bool(result.get("ok", false))
	ok = ok and int(result.get("ore_gained", 0)) == 2
	ok = ok and after_ore == before_ore + 2
	ok = ok and after_remaining == before_remaining - 1
	var detail: Dictionary = {
		"far_gather_rejected": far_rejected,
		"gather_ok": bool(result.get("ok", false)),
		"ore_before": before_ore,
		"ore_after": after_ore,
		"remaining_before": before_remaining,
		"remaining_after": after_remaining,
	}
	_add_check("gather_ore", ok, detail)
	_dispose_game(game)


func _check_repair_workshop() -> void:
	var game = _new_game(TEST_SEED)
	game.set_player_position(game.ore_nodes[0]["node"].position)
	game.gather_nearest_ore()
	game.set_player_position(game.ore_nodes[1]["node"].position)
	game.gather_nearest_ore()
	var ore_after_gather: int = game.ore

	game.apply_workshop_damage(75.0, "test")
	var damaged_hp: float = game.workshop_hp
	game.set_player_position(Vector3(0.0, 0.9, 2.0))
	var first_repair: Dictionary = game.repair_workshop()
	var after_first_hp: float = game.workshop_hp

	game.apply_workshop_damage(10.0, "test")
	var second_repair: Dictionary = game.repair_workshop()
	var after_second_hp: float = game.workshop_hp

	game.apply_workshop_damage(10.0, "test")
	var hp_before_failed_repair: float = game.workshop_hp
	var failed_repair: Dictionary = game.repair_workshop()

	var ok: bool = ore_after_gather == 4
	ok = ok and is_equal_approx(damaged_hp, 25.0)
	ok = ok and bool(first_repair.get("ok", false))
	ok = ok and is_equal_approx(after_first_hp, 60.0)
	ok = ok and bool(second_repair.get("ok", false))
	ok = ok and is_equal_approx(after_second_hp, 85.0)
	ok = ok and not bool(failed_repair.get("ok", true))
	ok = ok and is_equal_approx(game.workshop_hp, hp_before_failed_repair)
	ok = ok and game.ore == 0
	var detail: Dictionary = {
		"ore_after_gather": ore_after_gather,
		"damaged_hp": damaged_hp,
		"after_first_repair": after_first_hp,
		"after_second_repair": after_second_hp,
		"failed_repair_hp": game.workshop_hp,
		"ore_after_repairs": game.ore,
	}
	_add_check("repair_workshop", ok, detail)
	_dispose_game(game)


func _check_wave_progression_and_boss() -> void:
	var game = _new_game(TEST_SEED)
	var ok: bool = true
	var boss_seen: bool = false
	var boss_name: String = ""
	var wave_log: Array = []

	for expected_wave: int in range(1, 4):
		if game.wave != expected_wave or game.phase != "playing":
			ok = false
			break
		var has_boss: bool = false
		for drone: Dictionary in game.drones:
			if bool(drone["is_boss"]):
				has_boss = true
				boss_name = str(drone["node"].name)
		if expected_wave == 3 and has_boss:
			boss_seen = true
		if expected_wave != 3 and has_boss:
			ok = false
		var drone_count_before: int = game.drones.size()
		var pulses: int = _clear_active_wave(game)
		wave_log.append({
			"wave": expected_wave,
			"started_with_drones": drone_count_before,
			"had_boss": has_boss,
			"pulses": pulses,
			"phase_after_clear": game.phase,
			"wave_after_clear": game.wave,
		})
		if expected_wave < 3:
			var guard: int = 0
			while game.phase == "playing" and game.wave == expected_wave and guard < 80:
				game.tick(0.1)
				guard += 1
			if game.wave != expected_wave + 1 or game.drones.is_empty():
				ok = false
				break
		elif game.phase != "won":
			ok = false

	ok = ok and boss_seen
	ok = ok and game.phase == "won"
	ok = ok and game.boss_spawned
	ok = ok and game.boss_defeated
	ok = ok and game.drones.is_empty()
	ok = ok and str(game.get_hud_state().get("phase", "")) == "won"
	var detail: Dictionary = {
		"boss_seen": boss_seen,
		"boss_name": boss_name,
		"boss_defeated": game.boss_defeated,
		"final_phase": game.phase,
		"final_wave": game.wave,
		"wave_log": wave_log,
	}
	_add_check("three_waves_boss_and_win", ok, detail)
	_dispose_game(game)


func _check_lose_and_retry() -> void:
	var game = _new_game(TEST_SEED)
	var guard: int = 0
	while game.phase == "playing" and guard < 400:
		game.tick(0.25)
		guard += 1
	var lost_ok: bool = game.phase == "lost"
	lost_ok = lost_ok and game.workshop_hp == 0.0
	lost_ok = lost_ok and str(game.get_hud_state().get("phase", "")) == "lost"
	var lost_tick_count: int = guard

	game.retry()
	var retry_ok: bool = game.phase == "playing"
	retry_ok = retry_ok and game.wave == 1
	retry_ok = retry_ok and is_equal_approx(game.workshop_hp, 100.0)
	retry_ok = retry_ok and game.ore == 0
	retry_ok = retry_ok and game.drones.size() == 2
	retry_ok = retry_ok and not game.boss_defeated
	retry_ok = retry_ok and game.elapsed_time == 0.0
	var ok: bool = lost_ok and retry_ok
	var detail: Dictionary = {
		"lost": lost_ok,
		"lost_after_ticks": lost_tick_count,
		"workshop_hp_after_loss": 0.0 if lost_ok else game.workshop_hp,
		"retry_ok": retry_ok,
		"retry_phase": game.phase,
		"retry_wave": game.wave,
		"retry_workshop_hp": game.workshop_hp,
		"retry_drones": game.drones.size(),
	}
	_add_check("lose_and_retry", ok, detail)
	_dispose_game(game)


func _check_save_load_roundtrip() -> void:
	if FileAccess.file_exists(TEMP_SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(TEMP_SAVE_PATH))
	var game = _new_game(TEST_SEED)
	game.set_player_position(game.ore_nodes[0]["node"].position)
	game.gather_nearest_ore()
	game.set_player_position(game.ore_nodes[1]["node"].position)
	game.gather_nearest_ore()
	game.apply_workshop_damage(40.0, "test")
	game.set_player_position(Vector3(0.0, 0.9, 2.0))
	game.repair_workshop()
	game.tick(0.5)
	_clear_active_wave(game)
	var guard: int = 0
	while game.phase == "playing" and game.wave == 1 and guard < 80:
		game.tick(0.1)
		guard += 1
	game.tick(0.35)

	var wave_at_save: int = game.wave
	var drones_at_save: int = game.drones.size()
	var ore_at_save: int = game.ore
	var hash_before: String = game.get_state_hash()
	var save_result: Dictionary = game.save_game(TEMP_SAVE_PATH)
	var save_ok: bool = bool(save_result.get("ok", false)) and FileAccess.file_exists(TEMP_SAVE_PATH)

	# Mutate every major saved subsystem before loading.
	game.set_player_position(game.ore_nodes[2]["node"].position)
	game.gather_nearest_ore()
	game.apply_workshop_damage(25.0, "test")
	game.tick(0.8)
	var mutated_hash: String = game.get_state_hash()

	var load_result: Dictionary = game.load_game(TEMP_SAVE_PATH)
	var load_ok: bool = bool(load_result.get("ok", false))
	var hash_after: String = game.get_state_hash()
	var hash_roundtrip: bool = hash_before == hash_after
	var mutation_changed_hash: bool = mutated_hash != hash_before

	var ok: bool = save_ok and load_ok and hash_roundtrip and mutation_changed_hash
	ok = ok and game.wave == wave_at_save
	ok = ok and game.drones.size() == drones_at_save
	ok = ok and game.ore == ore_at_save
	var detail: Dictionary = {
		"save_ok": save_ok,
		"load_ok": load_ok,
		"hash_before": hash_before,
		"mutated_hash": mutated_hash,
		"hash_after": hash_after,
		"hash_roundtrip": hash_roundtrip,
		"wave_at_save": wave_at_save,
		"drones_at_save": drones_at_save,
		"ore_at_save": ore_at_save,
		"load_error": str(load_result.get("error", "")),
	}
	_add_check("save_load_roundtrip", ok, detail)
	_dispose_game(game)
	if FileAccess.file_exists(TEMP_SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(TEMP_SAVE_PATH))


func _check_corrupt_save_rejection() -> void:
	if FileAccess.file_exists(TEMP_SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(TEMP_SAVE_PATH))
	var game = _new_game(TEST_SEED)
	game.tick(0.25)
	var baseline_hash: String = game.get_state_hash()

	var malformed_file: FileAccess = FileAccess.open(TEMP_SAVE_PATH, FileAccess.WRITE)
	var wrote_malformed: bool = malformed_file != null
	if malformed_file != null:
		malformed_file.store_string("{ this is not valid JSON ]")
		malformed_file.close()
	var malformed_result: Dictionary = game.load_game(TEMP_SAVE_PATH)
	var unchanged_after_malformed: bool = game.get_state_hash() == baseline_hash

	# Write a structurally valid save, then tamper with a validated field.
	var initial_save: Dictionary = game.save_game(TEMP_SAVE_PATH)
	var tampered_written: bool = false
	if bool(initial_save.get("ok", false)):
		var read_file: FileAccess = FileAccess.open(TEMP_SAVE_PATH, FileAccess.READ)
		if read_file != null:
			var raw_text: String = read_file.get_as_text()
			read_file.close()
			var parsed: Variant = JSON.parse_string(raw_text)
			if typeof(parsed) == TYPE_DICTIONARY:
				var payload: Dictionary = parsed
				payload["workshop_hp"] = 9999.0
				var write_file: FileAccess = FileAccess.open(TEMP_SAVE_PATH, FileAccess.WRITE)
				if write_file != null:
					write_file.store_string(JSON.stringify(payload))
					write_file.close()
					tampered_written = true
	var tampered_result: Dictionary = game.load_game(TEMP_SAVE_PATH)
	var unchanged_after_tampered: bool = game.get_state_hash() == baseline_hash

	var ok: bool = wrote_malformed and tampered_written
	ok = ok and not bool(malformed_result.get("ok", true))
	ok = ok and not bool(tampered_result.get("ok", true))
	ok = ok and unchanged_after_malformed and unchanged_after_tampered
	var detail: Dictionary = {
		"malformed_rejected": not bool(malformed_result.get("ok", true)),
		"malformed_error": str(malformed_result.get("error", "")),
		"tampered_valid_json_rejected": not bool(tampered_result.get("ok", true)),
		"tampered_error": str(tampered_result.get("error", "")),
		"state_unchanged_after_malformed": unchanged_after_malformed,
		"state_unchanged_after_tampered": unchanged_after_tampered,
	}
	_add_check("corrupt_save_rejection", ok, detail)
	_dispose_game(game)
	if FileAccess.file_exists(TEMP_SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(TEMP_SAVE_PATH))


func _check_procedural_meshes() -> void:
	var game = _new_game(TEST_SEED)
	var stats: Dictionary = game.get_procedural_mesh_stats()
	var mesh_instances: int = int(stats.get("mesh_instance_count", 0))
	var unique_meshes: int = int(stats.get("unique_mesh_count", 0))
	var unique_vertices: int = int(stats.get("unique_vertex_total", 0))
	var instance_vertices: int = int(stats.get("instance_vertex_total", 0))
	var zero_vertex_meshes: int = int(stats.get("zero_vertex_meshes", 1))
	var non_array_meshes: int = int(stats.get("non_array_meshes", 1))
	var ok: bool = mesh_instances >= 20
	ok = ok and unique_meshes >= 8
	ok = ok and unique_vertices > 0
	ok = ok and instance_vertices > 0
	ok = ok and zero_vertex_meshes == 0
	ok = ok and non_array_meshes == 0
	var detail: Dictionary = stats.duplicate(true)
	detail["ok"] = ok
	_add_check("procedural_mesh_vertices", ok, detail)
	_dispose_game(game)


func _run_replay_scenario(game) -> void:
	game.tick(0.1)
	game.set_player_position(game.ore_nodes[0]["node"].position)
	game.gather_nearest_ore()
	game.tick(0.05)
	game.apply_workshop_damage(40.0, "replay")
	game.set_player_position(Vector3(0.0, 0.9, 2.0))
	game.repair_workshop()
	game.tick(0.1)
	for expected_wave: int in range(1, 4):
		_clear_active_wave(game)
		if expected_wave < 3:
			var guard: int = 0
			while game.phase == "playing" and game.wave == expected_wave and guard < 80:
				game.tick(0.1)
				guard += 1
	game.tick(0.2)


func _check_deterministic_replay() -> void:
	var game_a = _new_game(TEST_SEED)
	var game_b = _new_game(TEST_SEED)
	_run_replay_scenario(game_a)
	_run_replay_scenario(game_b)
	var hash_a: String = game_a.get_state_hash()
	var hash_b: String = game_b.get_state_hash()
	_deterministic_hash = hash_a
	var ok: bool = hash_a == hash_b
	ok = ok and not hash_a.is_empty()
	ok = ok and game_a.phase == "won" and game_b.phase == "won"
	ok = ok and int(game_a.get_hud_state().get("drones_remaining", -1)) == 0
	ok = ok and int(game_b.get_hud_state().get("drones_remaining", -1)) == 0
	var detail: Dictionary = {
		"hash_a": hash_a,
		"hash_b": hash_b,
		"hashes_equal": hash_a == hash_b,
		"phase_a": game_a.phase,
		"phase_b": game_b.phase,
		"wave_a": game_a.wave,
		"wave_b": game_b.wave,
	}
	_add_check("deterministic_replay_hash", ok, detail)
	_dispose_game(game_a)
	_dispose_game(game_b)
