extends SceneTree
## R6 Benchmark B legacy parity harness.
## Runs all 40 CNPGP Windforge gameplay contract cases against LegacyState,
## plus a scene-boot check proving the playable Godot scene consumes LegacyState.

const LegacyStateScript = preload("res://scripts/legacy_state.gd")
const MainScript = preload("res://main.gd")

var checks: Array = []
var started_ms: int = 0


func _initialize() -> void:
	started_ms = Time.get_ticks_msec()
	_run_contract_cases()
	_check_boot_scene()
	var passed := 0
	for check: Dictionary in checks:
		if bool(check.get("passed", false)):
			passed += 1
	var total := checks.size()
	var summary := {
		"schema_version": 1,
		"kind": "APGGE_R6_BENCHMARK_B_LEGACY_TESTS",
		"godot_version": str(Engine.get_version_info().get("string", "unknown")),
		"contract": "CNPGP_Workspace/games/windforge-expedition/contracts/gameplay-cases.json",
		"legacy_cases_total": 40,
		"legacy_cases_passed": _count_contract_passed(),
		"scene_checks_passed": _count_scene_passed(),
		"total": total,
		"passed": passed,
		"all_passed": total > 0 and passed == total,
		"checks": checks,
		"duration_ms": Time.get_ticks_msec() - started_ms,
	}
	print(JSON.stringify(summary, "", true))
	quit(0 if summary["all_passed"] else 1)


func _add(case_id: String, ok: bool, detail: Dictionary) -> void:
	checks.append({"id": case_id, "passed": ok, "detail": detail})


func _count_contract_passed() -> int:
	var count := 0
	for check: Dictionary in checks:
		if str(check.get("id", "")).begins_with("WF-CASE-") and bool(check.get("passed", false)):
			count += 1
	return count


func _count_scene_passed() -> int:
	var count := 0
	for check: Dictionary in checks:
		if not str(check.get("id", "")).begins_with("WF-CASE-") and bool(check.get("passed", false)):
			count += 1
	return count


func _new_state(seed_value: int = 71041):
	return LegacyStateScript.new(seed_value)


func _new_explore(seed_value: int = 71041, zone: int = 0):
	var state = _new_state(seed_value)
	state._spawn_explore_zone(zone)
	return state


func _find_node(state, kind: String) -> Dictionary:
	for node: Dictionary in state.nodes:
		if str(node["kind"]) == kind:
			return node
	return {}


func _collect_all_nodes(state) -> void:
	for node: Dictionary in state.nodes:
		if bool(node["collected"]):
			continue
		state.player_pos = Vector2(node["pos"])
		state.interact()


func _clear_combat(state) -> void:
	state.attack_damage = 999.0
	var guard := 0
	while state.phase_name() == "COMBAT" and guard < 20:
		guard += 1
		if state.enemies.is_empty():
			break
		state.player_pos = Vector2(state.enemies[0]["pos"])
		state.attack()


func _complete_full_loop(seed_value: int) -> Dictionary:
	var state = _new_state(seed_value)
	state.start_run()
	state.step(Vector2(1.0, 0.0), false, 0.1)
	for zone in range(3):
		_collect_all_nodes(state)
		state.player_pos = state.WORKSHOP_POS
		while state.repair_level < zone + 1:
			if not state.interact():
				break
		state.player_pos = state.GATE_POS
		state.interact()
		_clear_combat(state)
		state.choose_upgrade(0)
	if state.phase_name() == "EXTRACT":
		state.player_pos = state.EXTRACT_POS
		state.interact()
	return {
		"seed": seed_value,
		"phase": state.phase_name(),
		"complete": state.journey_complete,
		"upgrades": state.upgrades.size(),
		"stage": state.stage,
		"repair_level": state.repair_level,
	}


func _run_contract_cases() -> void:
	# 01
	var s = _new_state()
	_add("WF-CASE-01", s.phase_name() == "TITLE", {"phase": s.phase_name()})
	# 02
	s.start_run()
	_add("WF-CASE-02", s.phase_name() == "TUTORIAL" and s.journey_events.has("run_started"), {"phase": s.phase_name(), "events": s.journey_events.duplicate()})
	# 03
	s.step(Vector2(1.0, 0.0), false, 0.1)
	_add("WF-CASE-03", s.phase_name() == "EXPLORE" and s.stage == 0, {"phase": s.phase_name(), "stage": s.stage})
	# 04
	var kinds: Array = []
	for node: Dictionary in s.nodes:
		if not kinds.has(str(node["kind"])):
			kinds.append(str(node["kind"]))
	_add("WF-CASE-04", s.nodes.size() >= 2 and kinds.size() >= 2 and kinds.has("scrap") and kinds.has("aether"), {"nodes": s.nodes.size(), "kinds": kinds})
	# 05
	s = _new_explore()
	var scrap := _find_node(s, "scrap")
	s.player_pos = Vector2(scrap["pos"])
	var before := int(s.resources["scrap"])
	var collected_ok: bool = s.interact()
	_add("WF-CASE-05", collected_ok and int(s.resources["scrap"]) == before + 1 and bool(scrap["collected"]), {"scrap_before": before, "scrap_after": int(s.resources["scrap"]), "collected": bool(scrap["collected"])})
	# 06
	s = _new_explore()
	var aether := _find_node(s, "aether")
	s.player_pos = Vector2(aether["pos"])
	var aether_before := int(s.resources["aether"])
	var aether_ok: bool = s.interact()
	_add("WF-CASE-06", aether_ok and int(s.resources["aether"]) == aether_before + 1, {"aether_before": aether_before, "aether_after": int(s.resources["aether"])})
	# 07
	var repeat_ok: bool = s.interact()
	_add("WF-CASE-07", not repeat_ok and int(s.resources["aether"]) == aether_before + 1, {"repeat_interact": repeat_ok, "aether": int(s.resources["aether"])})
	# 08
	s = _new_explore()
	s.player_pos = s.WORKSHOP_POS
	var insufficient_ok: bool = s.interact()
	_add("WF-CASE-08", not insufficient_ok and s.repair_level == 0, {"interact": insufficient_ok, "repair_level": s.repair_level})
	# 09
	s.resources = {"scrap": 2, "aether": 1, "gear": 0}
	var repair1_ok: bool = s.interact()
	_add("WF-CASE-09", repair1_ok and s.repair_level == 1 and int(s.resources["scrap"]) == 0 and int(s.resources["aether"]) == 0, {"ok": repair1_ok, "repair_level": s.repair_level, "resources": s.resources.duplicate()})
	# 10
	s = _new_explore()
	s.player_pos = s.GATE_POS
	var locked_ok: bool = s.interact()
	_add("WF-CASE-10", not locked_ok and s.phase_name() == "EXPLORE", {"interact": locked_ok, "phase": s.phase_name()})
	# 11
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	var gate_ok: bool = s.interact()
	_add("WF-CASE-11", gate_ok and s.phase_name() == "COMBAT", {"interact": gate_ok, "phase": s.phase_name()})
	# 12
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	s.interact()
	var combat_kinds: Array = []
	for enemy: Dictionary in s.enemies:
		combat_kinds.append(str(enemy["kind"]))
	_add("WF-CASE-12", s.enemies.size() == 2 and combat_kinds.count("cinder_hound") == 1 and combat_kinds.count("slag_sentry") == 1, {"enemies": s.enemies.size(), "kinds": combat_kinds})
	# 13
	s.player_pos = Vector2(s.enemies[0]["pos"])
	var hp_before := float(s.enemies[0]["hp"])
	s.step(Vector2.ZERO, true, 0.1)
	_add("WF-CASE-13", float(s.enemies[0]["hp"]) < hp_before if not s.enemies.is_empty() else s.kills > 0, {"attack_serial": s.attack_serial, "hp_before": hp_before, "enemies_left": s.enemies.size(), "kills": s.kills})
	# 14
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	s.interact()
	_clear_combat(s)
	_add("WF-CASE-14", s.phase_name() == "UPGRADE" and s.enemies.is_empty(), {"phase": s.phase_name(), "enemies": s.enemies.size()})
	# 15
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	s.interact()
	_clear_combat(s)
	var before_upgrades: int = s.upgrades.size()
	var invalid_a: bool = s.choose_upgrade(-1)
	var invalid_b: bool = s.choose_upgrade(3)
	_add("WF-CASE-15", not invalid_a and not invalid_b and s.upgrades.size() == before_upgrades, {"invalid_negative": invalid_a, "invalid_high": invalid_b})
	# 16
	var dmg_before: float = s.attack_damage
	var range_before: float = s.attack_range
	var storm_ok: bool = s.choose_upgrade(0)
	_add("WF-CASE-16", storm_ok and is_equal_approx(s.attack_damage, dmg_before + 7.0) and is_equal_approx(s.attack_range, range_before + 0.15), {"ok": storm_ok, "damage": s.attack_damage, "range": s.attack_range})
	# 17
	_add("WF-CASE-17", s.phase_name() == "EXPLORE" and s.stage == 1, {"phase": s.phase_name(), "stage": s.stage})
	# 18
	s = _new_explore(71041, 1)
	_collect_all_nodes(s)
	var level2_cost: Dictionary = s._repair_costs()[1]
	_add("WF-CASE-18", s._can_pay(level2_cost) and int(s.resources["scrap"]) >= 3 and int(s.resources["gear"]) >= 2, {"resources": s.resources.duplicate(), "cost": level2_cost})
	# 19
	s = _new_explore(71041, 1)
	s.repair_level = 2
	s.player_pos = s.GATE_POS
	s.interact()
	_add("WF-CASE-19", s.phase_name() == "COMBAT" and s.enemies.size() == 3, {"phase": s.phase_name(), "enemies": s.enemies.size()})
	# 20
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	s.interact()
	var guard := 0
	while s.phase_name() == "COMBAT" and guard < 600:
		s.player_pos = Vector2(s.enemies[0]["pos"]) if not s.enemies.is_empty() else s.player_pos
		s.step(Vector2.ZERO, false, 0.1)
		guard += 1
	var dead_ok := s.phase_name() == "DEAD" and is_zero_approx(s.player_hp)
	var enemy_kinds_before_retry: Array = []
	for enemy: Dictionary in s.enemies:
		enemy_kinds_before_retry.append(str(enemy["kind"]))
	# 20
	_add("WF-CASE-20", dead_ok, {"phase": s.phase_name(), "hp": s.player_hp, "ticks": guard})
	# 21
	_add("WF-CASE-21", not s.can_save(), {"phase": s.phase_name(), "can_save": s.can_save()})
	# 22
	var retry_ok: bool = s.retry()
	var retry_kinds: Array = []
	for enemy: Dictionary in s.enemies:
		retry_kinds.append(str(enemy["kind"]))
	_add("WF-CASE-22", dead_ok and retry_ok and s.phase_name() == "COMBAT" and is_equal_approx(s.player_hp, s.player_max_hp) and retry_kinds == enemy_kinds_before_retry, {"dead_ok": dead_ok, "retry": retry_ok, "phase": s.phase_name(), "hp": s.player_hp, "enemies": retry_kinds})
	# 23
	s = _new_explore()
	var retry_outside: bool = s.retry()
	_add("WF-CASE-23", not retry_outside and s.phase_name() == "EXPLORE", {"retry_on_explore": retry_outside, "phase": s.phase_name()})
	# 24
	s = _new_explore(71041, 2)
	_collect_all_nodes(s)
	var level3_cost: Dictionary = s._repair_costs()[2]
	_add("WF-CASE-24", s._can_pay(level3_cost) and int(s.resources["scrap"]) >= 2 and int(s.resources["aether"]) >= 2 and int(s.resources["gear"]) >= 2, {"resources": s.resources.duplicate(), "cost": level3_cost})
	# 25
	s = _new_explore(71041, 2)
	s.resources = {"scrap": 2, "aether": 2, "gear": 2}
	s.repair_level = 2
	s.player_pos = s.WORKSHOP_POS
	var level3_ok: bool = s.interact()
	s.player_pos = s.GATE_POS
	var gate3_ok: bool = s.interact()
	_add("WF-CASE-25", level3_ok and s.repair_level == 3 and gate3_ok and s.phase_name() == "COMBAT" and s.boss_spawned, {"repair_ok": level3_ok, "repair_level": s.repair_level, "gate_ok": gate3_ok, "phase": s.phase_name(), "boss_spawned": s.boss_spawned})
	# 26
	var boss_kind := str(s.enemies[0]["kind"]) if not s.enemies.is_empty() else ""
	var boss_flag: bool = bool(s.enemies[0].get("boss", false)) if not s.enemies.is_empty() else false
	_add("WF-CASE-26", s.enemies.size() == 1 and boss_kind == "mire_colossus" and boss_flag, {"enemies": s.enemies.size(), "kind": boss_kind, "boss_flag": boss_flag})
	# 27
	_clear_combat(s)
	_add("WF-CASE-27", s.boss_defeated and s.phase_name() == "UPGRADE", {"boss_defeated": s.boss_defeated, "phase": s.phase_name()})
	# 28
	s = _new_explore(71041, 2)
	s.upgrades.clear()
	s.upgrades.append("Storm Edge")
	s.upgrades.append("Ember Heart")
	s.phase = 4
	s.stage = 2
	s.attack_damage = 41.0
	s.attack_range = 3.05
	s.player_max_hp = 130.0
	s.player_hp = 100.0
	var final_choice: bool = s.choose_upgrade(2)
	_add("WF-CASE-28", final_choice and s.phase_name() == "EXTRACT" and not s.journey_complete, {"ok": final_choice, "phase": s.phase_name(), "complete": s.journey_complete})
	# 29
	s.player_pos = Vector2(8.0, 8.0)
	var far_extract: bool = s.interact()
	_add("WF-CASE-29", not far_extract and s.phase_name() == "EXTRACT", {"interact": far_extract, "phase": s.phase_name()})
	# 30
	s.player_pos = s.EXTRACT_POS
	var lift_ok: bool = s.interact()
	_add("WF-CASE-30", lift_ok and s.phase_name() == "END", {"ok": lift_ok, "phase": s.phase_name()})
	# 31
	_add("WF-CASE-31", s.journey_complete and s.journey_events.has("journey_end"), {"complete": s.journey_complete, "events_tail": s.journey_events.slice(maxi(0, s.journey_events.size() - 3))})
	# 32
	s = _new_explore()
	var first_scrap := _find_node(s, "scrap")
	s.player_pos = Vector2(first_scrap["pos"])
	s.interact()
	var saved_explore: Dictionary = s.save_dict()
	var expected_resources: Dictionary = s.resources.duplicate(true)
	var expected_collected: Array = s._collected_node_ids()
	s.resources = {"scrap": 99, "aether": 99, "gear": 99}
	s.repair_level = 2
	var explore_load: bool = s.load_save(saved_explore)
	_add("WF-CASE-32", explore_load and s.phase_name() == "EXPLORE" and s.repair_level == 0 and s.resources == expected_resources and s._collected_node_ids() == expected_collected, {"load": explore_load, "resources": s.resources.duplicate(), "collected": s._collected_node_ids()})
	# 33
	s = _new_explore()
	s.repair_level = 1
	s.player_pos = s.GATE_POS
	s.interact()
	s.player_pos = Vector2(s.enemies[0]["pos"])
	s.attack()
	var saved_combat: Dictionary = s.save_dict()
	var combat_snapshot: Array = saved_combat["enemy_state"].duplicate(true)
	var combat_kinds_saved: Array = []
	for row: Dictionary in combat_snapshot:
		combat_kinds_saved.append(str(row["kind"]))
	s.enemies = []
	s.phase = 2
	var combat_load: bool = s.load_save(saved_combat)
	var loaded_kinds: Array = []
	for enemy: Dictionary in s.enemies:
		loaded_kinds.append(str(enemy["kind"]))
	var hp_ok: bool = s.enemies.size() == combat_snapshot.size()
	if hp_ok:
		for idx in range(s.enemies.size()):
			if not is_equal_approx(float(s.enemies[idx]["hp"]), float(combat_snapshot[idx]["hp"])):
				hp_ok = false
	_add("WF-CASE-33", combat_load and s.phase_name() == "COMBAT" and loaded_kinds == combat_kinds_saved and hp_ok, {"load": combat_load, "phase": s.phase_name(), "kinds": loaded_kinds, "hp_ok": hp_ok})
	# 34
	s = _new_state()
	_add("WF-CASE-34", not s.load_save_json("{ not valid json ]"), {"malformed_rejected": not s.load_save_json("{ not valid json ]")})
	# 35
	s = _new_explore()
	var wrong_schema: Dictionary = s.save_dict()
	wrong_schema["schema_version"] = 1
	_add("WF-CASE-35", not s.load_save(wrong_schema), {"wrong_schema_accepted": s.load_save(wrong_schema)})
	# 36
	var tamper_base: Dictionary = s.save_dict()
	var tamper_stage: Dictionary = tamper_base.duplicate(true)
	tamper_stage["stage"] = 3
	var tamper_resources: Dictionary = tamper_base.duplicate(true)
	tamper_resources["resources"] = {"scrap": -1, "aether": 0, "gear": 0}
	var tamper_upgrades: Dictionary = tamper_base.duplicate(true)
	tamper_upgrades["upgrades"] = ["Invalid Upgrade"]
	_add("WF-CASE-36", not s.load_save(tamper_stage) and not s.load_save(tamper_resources) and not s.load_save(tamper_upgrades), {"stage_rejected": not s.load_save(tamper_stage), "resources_rejected": not s.load_save(tamper_resources), "upgrades_rejected": not s.load_save(tamper_upgrades)})
	# 37
	var a = _new_state(1337)
	var b = _new_state(1337)
	for state in [a, b]:
		state.start_run()
		state.step(Vector2(1.0, 0.25), false, 0.1)
		state.player_pos = state.WORKSHOP_POS
		state.resources = {"scrap": 2, "aether": 1, "gear": 0}
		state.interact()
		state.player_pos = state.GATE_POS
		state.interact()
		state.step(Vector2.ZERO, false, 0.25)
	var same_sig: bool = a.signature() == b.signature()
	_add("WF-CASE-37", same_sig and not a.signature().is_empty(), {"same": same_sig, "length": a.signature().length()})
	# 38
	var c = _new_state(1338)
	c.start_run()
	c.step(Vector2(1.0, 0.25), false, 0.1)
	c.player_pos = c.WORKSHOP_POS
	c.resources = {"scrap": 2, "aether": 1, "gear": 0}
	c.interact()
	c.player_pos = c.GATE_POS
	c.interact()
	c.step(Vector2.ZERO, false, 0.25)
	_add("WF-CASE-38", c.signature() != a.signature(), {"same_seed": a.signature() == b.signature(), "changed_seed_diverged": c.signature() != a.signature()})
	# 39
	var seed_results: Array = []
	var all_loops_ok := true
	for seed_value in [1, 7, 42, 71041]:
		var result: Dictionary = _complete_full_loop(seed_value)
		seed_results.append(result)
		if not (bool(result["complete"]) and str(result["phase"]) == "END"):
			all_loops_ok = false
	_add("WF-CASE-39", all_loops_ok, {"seeds": seed_results})
	# 40
	var s40 = _new_state()
	var title_save: bool = s40.can_save()
	s40.start_run()
	var tutorial_save: bool = s40.can_save()
	s40.phase = 6
	var dead_save: bool = s40.can_save()
	s40.phase = 2
	var explore_save: bool = s40.can_save()
	_add("WF-CASE-40", not title_save and not tutorial_save and not dead_save and explore_save, {"title": title_save, "tutorial": tutorial_save, "dead": dead_save, "explore": explore_save})


func _check_boot_scene() -> void:
	var game = MainScript.new()
	game.auto_tick = false
	game.world_seed = 48003
	root.add_child(game)
	if not game.world_built:
		game._ready()
	var ok: bool = game.legacy_state != null
	ok = ok and game.legacy_state.phase_name() == "TITLE"
	ok = ok and game.player_node != null and game.workshop_node != null
	ok = ok and game.get_procedural_mesh_count() >= 20
	ok = ok and game.art_profile in ["painted-frontier", "inked-myth"]
	_add("BOOT-LEGACY-SCENE", ok, {
		"phase": game.legacy_state.phase_name() if game.legacy_state != null else "missing",
		"mesh_count": game.get_procedural_mesh_count(),
		"art_profile": game.art_profile,
	})
	root.remove_child(game)
	game.free()
