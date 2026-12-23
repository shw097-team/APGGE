extends Node3D
## APGGE R6 Benchmark B playable Godot 4.8 legacy-parity remake.
## Gameplay is delegated to scripts/legacy_state.gd (CNPGP Windforge contract:
## 3 zones, 3 resources, 3 repairs, 3 upgrades, gates, combat, boss, extract,
## save schema v2 and deterministic replay).

const Art = preload("res://scripts/procedural_art.gd")
const LegacyStateScript = preload("res://scripts/legacy_state.gd")

const SAVE_PATH := "user://windforge_legacy_save.json"
const PROFILES := ["painted-frontier", "inked-myth"]
const DEFAULT_SEED := 48003

var auto_tick: bool = true
var world_seed: int = DEFAULT_SEED
var world_built: bool = false
var art_profile: String = "painted-frontier"
var legacy_state = null

var static_root: Node3D = null
var node_root: Node3D = null
var enemy_root: Node3D = null
var player_node: Node3D = null
var workshop_node: Node3D = null
var gate_node: Node3D = null
var extract_node: Node3D = null
var camera: Camera3D = null
var key_light: DirectionalLight3D = null

var hud_layer: CanvasLayer = null
var hud_title: Label = null
var hud_stats: Label = null
var hud_objective: Label = null
var hud_message: Label = null
var hud_help: Label = null
var overlay: ColorRect = null
var overlay_title: Label = null
var overlay_body: Label = null

var _node_meshes: Dictionary = {}
var _enemy_meshes: Dictionary = {}
var _pending_attack: bool = false
var _save_error: String = ""
var _materials: Dictionary = {}

const PHASE_TITLE := 0
const PHASE_TUTORIAL := 1
const PHASE_EXPLORE := 2
const PHASE_COMBAT := 3
const PHASE_UPGRADE := 4
const PHASE_EXTRACT := 5
const PHASE_DEAD := 6
const PHASE_END := 7


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	art_profile = _parse_art_profile()
	legacy_state = LegacyStateScript.new(world_seed)
	_build_hud()
	_build_static_world()
	world_built = true
	_sync_visuals()


func _parse_art_profile() -> String:
	var env_profile := OS.get_environment("WINDFORGE_ART_PROFILE")
	if PROFILES.has(env_profile):
		return env_profile
	for arg in OS.get_cmdline_user_args():
		var text := str(arg)
		if text.begins_with("--art-profile="):
			var candidate := text.trim_prefix("--art-profile=")
			if PROFILES.has(candidate):
				return candidate
	return "painted-frontier"


func _palette() -> Dictionary:
	if art_profile == "inked-myth":
		return {
			"ground": Color(0.13, 0.15, 0.18),
			"accent": Color(0.74, 0.82, 0.76),
			"waste": Color(0.30, 0.24, 0.22),
			"ink": Color(0.05, 0.06, 0.08),
			"gold": Color(0.72, 0.60, 0.34),
		}
	return {
		"ground": Color(0.36, 0.27, 0.22),
		"accent": Color(0.92, 0.55, 0.29),
		"waste": Color(0.50, 0.34, 0.24),
		"ink": Color(0.16, 0.12, 0.13),
		"gold": Color(0.96, 0.72, 0.36),
	}


func _make_mat(key: String, color: Color, emission: float = 0.0, metallic: float = 0.12, roughness: float = 0.7) -> StandardMaterial3D:
	if _materials.has(key):
		var existing: StandardMaterial3D = _materials[key]
		existing.albedo_color = color
		existing.emission = color
		existing.emission_energy_multiplier = emission
		return existing
	var mat: StandardMaterial3D = Art.make_material(color, color, emission, metallic, roughness)
	_materials[key] = mat
	return mat


func _build_hud() -> void:
	hud_layer = CanvasLayer.new()
	hud_layer.name = "HUD"
	add_child(hud_layer)
	var panel := ColorRect.new()
	panel.name = "TopPanel"
	panel.position = Vector2(16, 14)
	panel.size = Vector2(900, 126)
	panel.color = Color(0.03, 0.04, 0.06, 0.80)
	hud_layer.add_child(panel)
	hud_title = Label.new()
	hud_title.name = "Title"
	hud_title.position = Vector2(18, 8)
	hud_title.size = Vector2(860, 28)
	hud_title.add_theme_font_size_override("font_size", 20)
	panel.add_child(hud_title)
	hud_stats = Label.new()
	hud_stats.name = "Stats"
	hud_stats.position = Vector2(18, 36)
	hud_stats.size = Vector2(860, 26)
	hud_stats.add_theme_font_size_override("font_size", 16)
	panel.add_child(hud_stats)
	hud_objective = Label.new()
	hud_objective.name = "Objective"
	hud_objective.position = Vector2(18, 62)
	hud_objective.size = Vector2(860, 28)
	hud_objective.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	panel.add_child(hud_objective)
	hud_message = Label.new()
	hud_message.name = "Message"
	hud_message.position = Vector2(18, 90)
	hud_message.size = Vector2(860, 28)
	panel.add_child(hud_message)
	hud_help = Label.new()
	hud_help.name = "Help"
	hud_help.position = Vector2(16, 680)
	hud_help.size = Vector2(1240, 28)
	hud_help.text = "WASD move | E interact/collect/repair/enter | SPACE/J attack | 1/2/3 upgrade | R retry | F5/F9 save/load | F2 art | ENTER start"
	hud_help.add_theme_font_size_override("font_size", 14)
	hud_layer.add_child(hud_help)
	overlay = ColorRect.new()
	overlay.name = "Overlay"
	overlay.position = Vector2(300, 220)
	overlay.size = Vector2(680, 230)
	overlay.color = Color(0.02, 0.03, 0.05, 0.90)
	hud_layer.add_child(overlay)
	overlay_title = Label.new()
	overlay_title.name = "OverlayTitle"
	overlay_title.position = Vector2(24, 24)
	overlay_title.size = Vector2(632, 42)
	overlay_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	overlay_title.add_theme_font_size_override("font_size", 26)
	overlay.add_child(overlay_title)
	overlay_body = Label.new()
	overlay_body.name = "OverlayBody"
	overlay_body.position = Vector2(24, 80)
	overlay_body.size = Vector2(632, 130)
	overlay_body.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	overlay_body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	overlay_body.add_theme_font_size_override("font_size", 17)
	overlay.add_child(overlay_body)


func _vec3_from_state(point: Vector2, y: float = 0.0) -> Vector3:
	return Vector3(point.x, y, point.y)


func _build_static_world() -> void:
	if static_root != null and is_instance_valid(static_root):
		remove_child(static_root)
		static_root.free()
	_materials.clear()
	_node_meshes.clear()
	_enemy_meshes.clear()
	var pal := _palette()
	static_root = Node3D.new()
	static_root.name = "LegacyWorld"
	add_child(static_root)

	var env_node := WorldEnvironment.new()
	env_node.name = "WorldEnvironment"
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = pal["ink"]
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = pal["accent"]
	env.ambient_light_energy = 0.42
	env.fog_enabled = true
	env.fog_density = 0.012
	env_node.environment = env
	static_root.add_child(env_node)

	key_light = DirectionalLight3D.new()
	key_light.name = "Sun"
	key_light.rotation_degrees = Vector3(-48.0, -32.0, 0.0)
	key_light.light_color = pal["gold"]
	key_light.light_energy = 1.75
	key_light.shadow_enabled = true
	static_root.add_child(key_light)

	var ground_mesh := Art.build_box(Vector3(27.0, 0.45, 27.0))
	Art.attach_mesh(static_root, ground_mesh, _make_mat("ground", pal["ground"], 0.0, 0.05, 0.95), "ArenaFloor", Vector3(0, -0.24, 0))
	for i in range(8):
		var ring_x := (i - 3.5) * 3.2
		Art.attach_mesh(static_root, Art.build_box(Vector3(0.12, 0.08, 24.0)), _make_mat("grid", pal["waste"], 0.05, 0.25, 0.8), "GridX%d" % i, Vector3(ring_x, 0.03, 0))
		Art.attach_mesh(static_root, Art.build_box(Vector3(24.0, 0.08, 0.12)), _make_mat("grid", pal["waste"], 0.05, 0.25, 0.8), "GridZ%d" % i, Vector3(0, 0.03, ring_x))

	workshop_node = Node3D.new()
	workshop_node.name = "Workshop"
	workshop_node.position = _vec3_from_state(legacy_state.WORKSHOP_POS, 0.0)
	static_root.add_child(workshop_node)
	Art.attach_mesh(workshop_node, Art.build_box(Vector3(2.7, 1.2, 2.3)), _make_mat("workshop", pal["waste"], 0.05, 0.3, 0.62), "Base", Vector3(0, 0.6, 0))
	Art.attach_mesh(workshop_node, Art.build_crystal(0.48, 2.4, 6), _make_mat("forge", pal["accent"], 1.4, 0.2, 0.32), "CoreCrystal", Vector3(0, 2.1, 0))
	Art.attach_mesh(workshop_node, Art.build_box(Vector3(0.28, 2.1, 0.28)), _make_mat("beam", pal["gold"], 0.2, 0.45, 0.5), "Anvil", Vector3(1.25, 1.05, 0.0))

	gate_node = Node3D.new()
	gate_node.name = "BreachGate"
	gate_node.position = _vec3_from_state(legacy_state.GATE_POS, 0.0)
	static_root.add_child(gate_node)
	Art.attach_mesh(gate_node, Art.build_box(Vector3(0.45, 3.8, 0.45)), _make_mat("gatepost", pal["ink"], 0.08, 0.45, 0.52), "PostL", Vector3(-2.1, 1.9, 0))
	Art.attach_mesh(gate_node, Art.build_box(Vector3(0.45, 3.8, 0.45)), _make_mat("gatepost", pal["ink"], 0.08, 0.45, 0.52), "PostR", Vector3(2.1, 1.9, 0))
	Art.attach_mesh(gate_node, Art.build_box(Vector3(4.7, 0.42, 0.55)), _make_mat("gatepost", pal["ink"], 0.08, 0.45, 0.52), "Lintel", Vector3(0, 3.8, 0))

	extract_node = Node3D.new()
	extract_node.name = "ExtractionLift"
	extract_node.position = _vec3_from_state(legacy_state.EXTRACT_POS, 0.0)
	static_root.add_child(extract_node)
	Art.attach_mesh(extract_node, Art.build_crystal(1.15, 0.30, 12), _make_mat("lift", pal["accent"], 1.25, 0.25, 0.38), "LiftPad", Vector3(0, 0.16, 0))

	player_node = Node3D.new()
	player_node.name = "Player"
	static_root.add_child(player_node)
	Art.attach_mesh(player_node, Art.build_crystal(0.48, 1.5, 8), _make_mat("player", pal["accent"], 0.95, 0.2, 0.36), "Scout", Vector3(0, 0.95, 0))
	var ring := MeshInstance3D.new()
	ring.name = "PlayerRing"
	ring.mesh = Art.build_crystal(0.62, 0.10, 16)
	ring.material_override = _make_mat("player", pal["accent"], 0.95, 0.2, 0.36)
	ring.position = Vector3(0, 0.08, 0)
	player_node.add_child(ring)

	node_root = Node3D.new()
	node_root.name = "ResourceNodes"
	static_root.add_child(node_root)
	enemy_root = Node3D.new()
	enemy_root.name = "Enemies"
	static_root.add_child(enemy_root)

	camera = Camera3D.new()
	camera.name = "Camera"
	camera.fov = 50.0
	camera.look_at_from_position(Vector3(0.0, 13.5, 15.5), Vector3(0.0, 0.4, -1.0), Vector3.UP)
	camera.current = true
	static_root.add_child(camera)


func _key_name_node(kind: String) -> String:
	return "Node_" + kind


func _rebuild_node_visuals_if_needed() -> void:
	var expected_ids: Array = []
	for node: Dictionary in legacy_state.nodes:
		expected_ids.append(str(node["id"]))
	for child in node_root.get_children():
		var child_id := str(child.get_meta("node_id", ""))
		if not expected_ids.has(child_id):
			child.queue_free()
	for raw_node: Dictionary in legacy_state.nodes:
		var node_id := str(raw_node["id"])
		if _node_meshes.has(node_id) and is_instance_valid(_node_meshes[node_id]):
			continue
		var kind := str(raw_node["kind"])
		var pal := _palette()
		var color: Color = pal["gold"] if kind == "scrap" else (Color(0.33, 0.72, 0.93) if kind == "aether" else Color(0.76, 0.48, 0.93))
		var holder := Node3D.new()
		holder.name = "Resource_%s" % node_id
		holder.set_meta("node_id", node_id)
		holder.position = _vec3_from_state(Vector2(raw_node["pos"]), 0.0)
		node_root.add_child(holder)
		var shape := Art.build_crystal(0.36, 1.05, 6) if kind != "scrap" else Art.build_box(Vector3(0.75, 0.62, 0.62))
		Art.attach_mesh(holder, shape, _make_mat("resource_" + kind, color, 0.85, 0.15, 0.48), "ResourceMesh", Vector3(0, 0.62, 0))
		_node_meshes[node_id] = holder


func _rebuild_enemy_visuals_if_needed() -> void:
	var expected_ids: Array = []
	for enemy: Dictionary in legacy_state.enemies:
		expected_ids.append(str(enemy["id"]))
	for child in enemy_root.get_children():
		var child_id := str(child.get_meta("enemy_id", ""))
		if not expected_ids.has(child_id):
			child.queue_free()
			_enemy_meshes.erase(child_id)
	for raw_enemy: Dictionary in legacy_state.enemies:
		var enemy_id := str(raw_enemy["id"])
		if _enemy_meshes.has(enemy_id) and is_instance_valid(_enemy_meshes[enemy_id]):
			continue
		var kind := str(raw_enemy["kind"])
		var pal := _palette()
		var color := Color(0.90, 0.39, 0.29) if kind == "cinder_hound" else (Color(0.63, 0.56, 0.88) if kind == "slag_sentry" else Color(0.75, 0.24, 0.48))
		var holder := Node3D.new()
		holder.name = "Enemy_%s" % enemy_id
		holder.set_meta("enemy_id", enemy_id)
		enemy_root.add_child(holder)
		var radius := 0.42 if kind == "cinder_hound" else (0.52 if kind == "slag_sentry" else 0.95)
		var height := 0.95 if kind == "cinder_hound" else (1.25 if kind == "slag_sentry" else 2.25)
		Art.attach_mesh(holder, Art.build_crystal(radius, height, 6), _make_mat("enemy_" + kind, color, 0.95, 0.2, 0.42), "EnemyMesh", Vector3(0, height * 0.5, 0))
		_enemy_meshes[enemy_id] = holder


func _sync_visuals() -> void:
	if not world_built or legacy_state == null:
		return
	player_node.position = _vec3_from_state(legacy_state.player_pos, 0.0)
	workshop_node.position = _vec3_from_state(legacy_state.WORKSHOP_POS, 0.0)
	gate_node.position = _vec3_from_state(legacy_state.GATE_POS, 0.0)
	extract_node.position = _vec3_from_state(legacy_state.EXTRACT_POS, 0.0)
	gate_node.visible = legacy_state.phase in [PHASE_EXPLORE, PHASE_COMBAT, PHASE_UPGRADE, PHASE_DEAD]
	extract_node.visible = legacy_state.phase in [PHASE_EXTRACT, PHASE_END]
	_rebuild_node_visuals_if_needed()
	_rebuild_enemy_visuals_if_needed()
	for raw_node: Dictionary in legacy_state.nodes:
		var node_id := str(raw_node["id"])
		if _node_meshes.has(node_id) and is_instance_valid(_node_meshes[node_id]):
			var holder: Node3D = _node_meshes[node_id]
			holder.visible = legacy_state.phase == PHASE_EXPLORE and not bool(raw_node["collected"])
			holder.position = _vec3_from_state(Vector2(raw_node["pos"]), 0.0)
	for raw_enemy: Dictionary in legacy_state.enemies:
		var enemy_id := str(raw_enemy["id"])
		if _enemy_meshes.has(enemy_id) and is_instance_valid(_enemy_meshes[enemy_id]):
			var holder: Node3D = _enemy_meshes[enemy_id]
			holder.visible = legacy_state.phase == PHASE_COMBAT
			holder.position = _vec3_from_state(Vector2(raw_enemy["pos"]), 0.0)
	_refresh_hud()


func _refresh_hud() -> void:
	if hud_layer == null:
		return
	hud_title.text = "WINDFORGE EXPEDITION — %s — %s" % [legacy_state.phase_name(), art_profile]
	hud_stats.text = "ZONE %d | REPAIR %d/3 | SCRAP %d  AETHER %d  GEAR %d | HP %d/%d | KILLS %d" % [
		legacy_state.stage + 1,
		legacy_state.repair_level,
		int(legacy_state.resources["scrap"]),
		int(legacy_state.resources["aether"]),
		int(legacy_state.resources["gear"]),
		int(round(legacy_state.player_hp)),
		int(round(legacy_state.player_max_hp)),
		legacy_state.kills,
	]
	match legacy_state.phase:
		PHASE_TITLE:
			hud_objective.text = "Press ENTER to begin the Windforge Expedition."
		PHASE_TUTORIAL:
			hud_objective.text = "Move with WASD/arrows or press SPACE to enter Zone 1."
		PHASE_EXPLORE:
			hud_objective.text = "Zone %d: gather scrap/aether/gear, repair the workshop (E), then enter the powered gate." % (legacy_state.stage + 1)
		PHASE_COMBAT:
			hud_objective.text = "Combat %d: strike nearby enemies with SPACE/J, survive, and clear all targets." % (legacy_state.stage + 1)
		PHASE_UPGRADE:
			hud_objective.text = "Choose a forge boon: [1] Storm Edge [2] Ember Heart [3] Gale Step"
		PHASE_EXTRACT:
			hud_objective.text = "Return to the extraction lift and press E."
		PHASE_DEAD:
			hud_objective.text = "You fell in battle. Press R to retry the current encounter."
		PHASE_END:
			hud_objective.text = "Expedition complete. Press ENTER to start a new run."
	hud_message.text = legacy_state.message
	overlay.visible = legacy_state.phase in [PHASE_TITLE, PHASE_UPGRADE, PHASE_DEAD, PHASE_END]
	match legacy_state.phase:
		PHASE_TITLE:
			overlay_title.text = "WINDFORGE EXPEDITION"
			overlay_body.text = "A Godot 4.8 legacy-profile remake\n\nENTER / SPACE — start expedition\nWASD move · E interact · SPACE/J attack\nF2 art profile · F5/F9 save/load"
		PHASE_UPGRADE:
			overlay_title.text = "FORGE BOON"
			overlay_body.text = "[1] Storm Edge — +7 damage, +0.15 range\n[2] Ember Heart — +30 max HP, heal 50\n[3] Gale Step — +1.2 speed, faster attack"
		PHASE_DEAD:
			overlay_title.text = "THE FORGE CLAIMED YOU"
			overlay_body.text = "Press R to retry the current encounter."
		PHASE_END:
			overlay_title.text = "EXPEDITION COMPLETE"
			overlay_body.text = "Forge wind freed.\nPress ENTER to start a new run."


func _input(event: InputEvent) -> void:
	if not (event is InputEventKey):
		return
	var key_event: InputEventKey = event
	if not key_event.pressed or key_event.echo:
		return
	var code: int = key_event.keycode
	if code == KEY_F2:
		toggle_art_profile()
		return
	if code == KEY_F5:
		save_game(SAVE_PATH)
		return
	if code == KEY_F9:
		load_game(SAVE_PATH)
		return
	if legacy_state == null:
		return
	match legacy_state.phase:
		PHASE_TITLE:
			if code == KEY_ENTER or code == KEY_KP_ENTER or code == KEY_SPACE:
				legacy_state.start_run()
				_sync_visuals()
		PHASE_TUTORIAL:
			if code == KEY_ENTER or code == KEY_KP_ENTER or code == KEY_SPACE:
				legacy_state.step(Vector2.ZERO, true, 0.1)
				_sync_visuals()
		PHASE_EXPLORE, PHASE_EXTRACT:
			if code == KEY_E:
				legacy_state.interact()
				_sync_visuals()
		PHASE_COMBAT:
			if code == KEY_SPACE or code == KEY_J:
				_pending_attack = true
		PHASE_UPGRADE:
			if code == KEY_1:
				legacy_state.choose_upgrade(0)
				_sync_visuals()
			elif code == KEY_2:
				legacy_state.choose_upgrade(1)
				_sync_visuals()
			elif code == KEY_3:
				legacy_state.choose_upgrade(2)
				_sync_visuals()
		PHASE_DEAD:
			if code == KEY_R:
				legacy_state.retry()
				_sync_visuals()
		PHASE_END:
			if code == KEY_ENTER or code == KEY_KP_ENTER:
				legacy_state.start_run()
				_sync_visuals()


func _physics_process(delta: float) -> void:
	if not auto_tick or not world_built or legacy_state == null:
		return
	var move := Vector2.ZERO
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT):
		move.x -= 1.0
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT):
		move.x += 1.0
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP):
		move.y -= 1.0
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN):
		move.y += 1.0
	if move.length() > 0.01:
		move = move.normalized()
	var attack_now := _pending_attack
	_pending_attack = false
	if legacy_state.phase in [PHASE_TUTORIAL, PHASE_EXPLORE, PHASE_COMBAT, PHASE_EXTRACT]:
		legacy_state.step(move, attack_now, delta)
		_sync_visuals()


func toggle_art_profile() -> void:
	var index := PROFILES.find(art_profile)
	art_profile = PROFILES[(index + 1) % PROFILES.size()]
	_build_static_world()
	_sync_visuals()


func set_art_profile(profile_name: String) -> void:
	if PROFILES.has(profile_name):
		art_profile = profile_name
		_build_static_world()
		_sync_visuals()


func save_game(path: String = SAVE_PATH) -> Dictionary:
	if legacy_state == null or not legacy_state.can_save():
		_save_error = "current phase is not saveable"
		return {"ok": false, "error": _save_error}
	var file := FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		_save_error = "unable to open save path"
		return {"ok": false, "error": _save_error}
	file.store_string(JSON.stringify(legacy_state.save_dict()))
	file.close()
	_save_error = ""
	return {"ok": true, "error": ""}


func load_game(path: String = SAVE_PATH) -> Dictionary:
	if not FileAccess.file_exists(path):
		_save_error = "save file not found"
		return {"ok": false, "error": _save_error}
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		_save_error = "unable to open save path"
		return {"ok": false, "error": _save_error}
	var raw := file.get_as_text()
	file.close()
	if legacy_state == null or not legacy_state.load_save_json(raw):
		_save_error = "invalid save payload"
		return {"ok": false, "error": _save_error}
	_save_error = ""
	_sync_visuals()
	return {"ok": true, "error": ""}


func get_hud_state() -> Dictionary:
	return {
		"title": "Windforge Expedition",
		"phase": legacy_state.phase_name() if legacy_state != null else "MISSING",
		"stage": legacy_state.stage if legacy_state != null else -1,
		"resources": legacy_state.resources.duplicate(true) if legacy_state != null else {},
		"repair_level": legacy_state.repair_level if legacy_state != null else -1,
		"player_hp": legacy_state.player_hp if legacy_state != null else 0.0,
		"player_max_hp": legacy_state.player_max_hp if legacy_state != null else 0.0,
		"upgrades": legacy_state.upgrades.duplicate() if legacy_state != null else [],
		"enemies": legacy_state.enemies.size() if legacy_state != null else 0,
		"message": legacy_state.message if legacy_state != null else "",
		"art_profile": art_profile,
	}


func _count_mesh_instances(node: Node) -> int:
	var count := 0
	if node is MeshInstance3D:
		count += 1
	for child in node.get_children():
		count += _count_mesh_instances(child)
	return count


func get_procedural_mesh_count() -> int:
	return _count_mesh_instances(self)
