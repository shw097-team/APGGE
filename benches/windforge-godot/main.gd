extends Node3D
## Windforge: Legacy Pulse
## A self-contained Godot 4.8 3D action-defense remake built entirely from code.
##
## The legacy gameplay loop is preserved as an explicit state machine:
## gather ore -> repair workshop -> pulse drones -> survive 3 waves (boss on wave 3)
## -> win, or lose when the workshop is destroyed -> retry. JSON save/load includes
## strict validation and deterministic replay support.

const Art = preload("res://scripts/procedural_art.gd")
const DeterministicRng = preload("res://scripts/deterministic_rng.gd")

const GAME_TITLE: String = "Windforge: Legacy Pulse"
const SAVE_VERSION: int = 1
const DEFAULT_SEED: int = 48003
const DEFAULT_SAVE_PATH: String = "user://windforge_save.json"

const MAX_WAVES: int = 3
const ORE_COUNT: int = 6
const ORE_MAX: int = 3
const GATHER_YIELD: int = 2
const GATHER_RANGE: float = 3.2
const REPAIR_COST: int = 2
const REPAIR_AMOUNT: float = 35.0
const REPAIR_RANGE: float = 5.5
const WORKSHOP_MAX_HP: float = 100.0
const MAX_FORGE_ENERGY: float = 100.0
const PULSE_ENERGY_COST: float = 20.0
const ENERGY_REGEN: float = 25.0
const PULSE_RANGE: float = 5.5
const PULSE_DAMAGE: float = 2.0
const PULSE_COOLDOWN: float = 0.45
const PULSE_FLASH_TIME: float = 0.18
const WAVE_CLEAR_DELAY: float = 1.2
const DRONE_ATTACK_RANGE: float = 2.6
const MOVE_SPEED: float = 7.5
const WORLD_HALF_EXTENT: float = 18.0
const PLAYER_Y: float = 0.9
const MAX_SAVE_DRONES: int = 32

# Public run state (also consumed by tests and HUD snapshots).
var world_seed: int = DEFAULT_SEED
var auto_tick: bool = true
var simulation_enabled: bool = true
var phase: String = "playing"
var wave: int = 1
var elapsed_time: float = 0.0
var workshop_hp: float = WORKSHOP_MAX_HP
var ore: int = 0
var forge_energy: float = MAX_FORGE_ENERGY
var pulse_cooldown: float = 0.0
var wave_clear_timer: float = 0.0
var next_drone_id: int = 1
var boss_spawned: bool = false
var boss_defeated: bool = false

# Entity state.
var ore_nodes: Array = []
var drones: Array = []

# Scene node references.
var world_root: Node3D = null
var player_node: Node3D = null
var workshop_node: Node3D = null
var forge_core_node: Node3D = null
var forge_crystal: MeshInstance3D = null
var ore_root: Node3D = null
var drone_root: Node3D = null
var pulse_visual: MeshInstance3D = null
var hud_layer: CanvasLayer = null

# Runtime internals.
var _world_built: bool = false
var _rng = null
var _layout_rng = null
var _pulse_flash_timer: float = 0.0
var _last_message: String = "Defend the Windforge."
var _materials: Dictionary = {}
var _mesh_ore: ArrayMesh = null
var _mesh_drone: ArrayMesh = null
var _mesh_drone_wing: ArrayMesh = null
var _mesh_boss: ArrayMesh = null
var _hud_title_label: Label = null
var _hud_wave_label: Label = null
var _hud_workshop_label: Label = null
var _hud_workshop_bar: ProgressBar = null
var _hud_ore_label: Label = null
var _hud_energy_label: Label = null
var _hud_status_label: Label = null
var _hud_help_label: Label = null


func _ready() -> void:
	if not _world_built:
		_build_static_world()
		_build_hud()
		_ensure_input_actions()
		_world_built = true
	start_new_game(world_seed)


func _physics_process(delta: float) -> void:
	if not auto_tick or not _world_built:
		return
	if phase == "playing":
		var input_vector: Vector2 = Input.get_vector("move_left", "move_right", "move_forward", "move_back")
		if input_vector.length_squared() > 0.0001:
			move_player(input_vector.normalized(), MOVE_SPEED * delta)
	if Input.is_action_just_pressed("gather"):
		gather_nearest_ore()
	if Input.is_action_just_pressed("repair"):
		repair_workshop()
	if Input.is_action_just_pressed("pulse"):
		pulse_attack()
	if Input.is_action_just_pressed("save_game"):
		save_game()
	if Input.is_action_just_pressed("load_game"):
		load_game()
	if Input.is_action_just_pressed("retry"):
		retry()
	tick(delta)


# -----------------------------------------------------------------------------
# World construction and procedural 3D presentation
# -----------------------------------------------------------------------------

func _build_static_world() -> void:
	world_root = Node3D.new()
	world_root.name = "WorldRoot"
	add_child(world_root)

	_materials = {
		"ground": Art.make_material(Color(0.10, 0.15, 0.20), Color(0.0, 0.0, 0.0), 0.0, 0.05, 0.94),
		"path": Art.make_material(Color(0.24, 0.23, 0.20), Color(0.0, 0.0, 0.0), 0.0, 0.05, 0.90),
		"player": Art.make_material(Color(0.10, 0.72, 0.76), Color(0.05, 0.65, 0.72), 0.8, 0.35, 0.42),
		"workshop": Art.make_material(Color(0.47, 0.31, 0.17), Color(0.0, 0.0, 0.0), 0.0, 0.22, 0.72),
		"roof": Art.make_material(Color(0.30, 0.13, 0.10), Color(0.0, 0.0, 0.0), 0.0, 0.18, 0.68),
		"core": Art.make_material(Color(0.18, 0.84, 0.96), Color(0.15, 0.80, 1.0), 2.4, 0.30, 0.28),
		"ore": Art.make_material(Color(0.96, 0.62, 0.16), Color(1.0, 0.48, 0.08), 1.8, 0.30, 0.36),
		"drone": Art.make_material(Color(0.82, 0.14, 0.24), Color(0.9, 0.05, 0.12), 0.9, 0.25, 0.45),
		"boss": Art.make_material(Color(0.62, 0.18, 0.86), Color(0.72, 0.12, 1.0), 1.6, 0.35, 0.34),
		"pulse": Art.make_material(Color(0.15, 0.82, 0.98, 0.42), Color(0.10, 0.8, 1.0), 2.2, 0.0, 0.30),
	}
	_materials["pulse"].transparency = BaseMaterial3D.TRANSPARENCY_ALPHA

	_mesh_ore = Art.build_crystal(0.56, 1.65, 6)
	_mesh_drone = Art.build_crystal(0.62, 1.45, 5)
	_mesh_drone_wing = Art.build_box(Vector3(1.0, 0.16, 0.62))
	_mesh_boss = Art.build_crystal(1.14, 2.75, 8)

	var environment_node: WorldEnvironment = WorldEnvironment.new()
	environment_node.name = "WorldEnvironment"
	var environment: Environment = Environment.new()
	environment.background_mode = Environment.BG_COLOR
	environment.background_color = Color(0.025, 0.040, 0.075)
	environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	environment.ambient_light_color = Color(0.38, 0.50, 0.68)
	environment.ambient_light_energy = 0.95
	environment.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	environment_node.environment = environment
	world_root.add_child(environment_node)

	var sun: DirectionalLight3D = DirectionalLight3D.new()
	sun.name = "Sun"
	sun.rotation_degrees = Vector3(-52.0, -34.0, 0.0)
	sun.light_color = Color(1.0, 0.92, 0.78)
	sun.light_energy = 1.2
	world_root.add_child(sun)

	var camera: Camera3D = Camera3D.new()
	camera.name = "Camera"
	camera.fov = 48.0
	world_root.add_child(camera)
	var camera_transform: Transform3D = Transform3D(Basis.IDENTITY, Vector3(19.0, 22.0, 19.0))
	camera.transform = camera_transform.looking_at(Vector3(0.0, 0.6, 0.0), Vector3.UP)
	camera.current = true

	# Ground and a pair of stylized wind lanes.
	Art.attach_mesh(world_root, Art.build_box(Vector3(38.0, 0.25, 38.0)), _materials["ground"], "Ground", Vector3(0.0, -0.125, 0.0))
	Art.attach_mesh(world_root, Art.build_box(Vector3(31.0, 0.05, 1.2)), _materials["path"], "PathEastWest", Vector3(0.0, 0.025, 0.0))
	Art.attach_mesh(world_root, Art.build_box(Vector3(1.2, 0.05, 31.0)), _materials["path"], "PathNorthSouth", Vector3(0.0, 0.028, 0.0))

	# Workshop.
	workshop_node = Node3D.new()
	workshop_node.name = "Workshop"
	workshop_node.position = Vector3.ZERO
	world_root.add_child(workshop_node)
	Art.attach_mesh(workshop_node, Art.build_box(Vector3(4.4, 1.6, 4.4)), _materials["workshop"], "Base", Vector3(0.0, 0.8, 0.0))
	Art.attach_mesh(workshop_node, Art.build_box(Vector3(4.9, 0.35, 4.9)), _materials["roof"], "Roof", Vector3(0.0, 1.78, 0.0))
	Art.attach_mesh(workshop_node, Art.build_box(Vector3(1.25, 3.0, 1.25)), _materials["workshop"], "Tower", Vector3(-1.35, 2.25, -1.35))
	Art.attach_mesh(workshop_node, Art.build_crystal(0.42, 1.2, 6), _materials["core"], "Beacon", Vector3(-1.35, 4.2, -1.35))

	# Forge core (separate interactable landmark / energy visual).
	forge_core_node = Node3D.new()
	forge_core_node.name = "ForgeCore"
	forge_core_node.position = Vector3(5.0, 0.0, 0.0)
	world_root.add_child(forge_core_node)
	Art.attach_mesh(forge_core_node, Art.build_box(Vector3(1.9, 0.5, 1.9)), _materials["workshop"], "Pedestal", Vector3(0.0, 0.25, 0.0))
	forge_crystal = Art.attach_mesh(forge_core_node, Art.build_crystal(0.74, 2.0, 7), _materials["core"], "CoreCrystal", Vector3(0.0, 1.65, 0.0))

	# Four decorative wind pylons frame the defense arena.
	for index: int in range(4):
		var angle: float = TAU * float(index) / 4.0 + PI * 0.25
		var pylon_position: Vector3 = Vector3(cos(angle) * 13.5, 0.0, sin(angle) * 13.5)
		var pylon: Node3D = Node3D.new()
		pylon.name = "WindPylon_%d" % (index + 1)
		pylon.position = pylon_position
		world_root.add_child(pylon)
		Art.attach_mesh(pylon, Art.build_box(Vector3(0.75, 2.6, 0.75)), _materials["workshop"], "Mast", Vector3(0.0, 1.3, 0.0))
		Art.attach_mesh(pylon, Art.build_crystal(0.38, 0.9, 4), _materials["core"], "Finial", Vector3(0.0, 3.0, 0.0))

	# Player.
	player_node = Node3D.new()
	player_node.name = "Player"
	player_node.position = Vector3(0.0, PLAYER_Y, 5.5)
	world_root.add_child(player_node)
	Art.attach_mesh(player_node, Art.build_box(Vector3(0.84, 1.26, 0.84)), _materials["player"], "Body", Vector3.ZERO)
	Art.attach_mesh(player_node, Art.build_crystal(0.38, 0.82, 5), _materials["core"], "Crest", Vector3(0.0, 1.0, 0.0))

	# Pulse area visual (hidden until used).
	pulse_visual = Art.attach_mesh(
			world_root,
			Art.build_crystal(PULSE_RANGE, 0.12, 12),
			_materials["pulse"],
			"PulseVisual",
			Vector3(0.0, 0.18, 0.0)
	)
	pulse_visual.visible = false

	ore_root = Node3D.new()
	ore_root.name = "OreNodes"
	world_root.add_child(ore_root)
	drone_root = Node3D.new()
	drone_root.name = "Drones"
	world_root.add_child(drone_root)


func _build_hud() -> void:
	hud_layer = CanvasLayer.new()
	hud_layer.name = "HUD"
	add_child(hud_layer)

	var backdrop: ColorRect = ColorRect.new()
	backdrop.name = "HudBackdrop"
	backdrop.color = Color(0.015, 0.03, 0.065, 0.80)
	backdrop.position = Vector2(16.0, 16.0)
	backdrop.size = Vector2(450.0, 224.0)
	hud_layer.add_child(backdrop)

	var stack: VBoxContainer = VBoxContainer.new()
	stack.name = "HudStack"
	stack.position = Vector2(14.0, 10.0)
	stack.size = Vector2(422.0, 204.0)
	stack.add_theme_constant_override("separation", 3)
	backdrop.add_child(stack)

	_hud_title_label = _make_hud_label(stack, "TitleLabel", 19, Color(0.78, 0.94, 1.0))
	_hud_title_label.text = GAME_TITLE
	_hud_wave_label = _make_hud_label(stack, "WaveLabel", 15, Color(1.0, 0.88, 0.58))
	_hud_workshop_label = _make_hud_label(stack, "WorkshopLabel", 14, Color(0.94, 0.97, 1.0))
	_hud_workshop_bar = ProgressBar.new()
	_hud_workshop_bar.name = "WorkshopBar"
	_hud_workshop_bar.custom_minimum_size = Vector2(400.0, 13.0)
	_hud_workshop_bar.max_value = WORKSHOP_MAX_HP
	_hud_workshop_bar.show_percentage = false
	stack.add_child(_hud_workshop_bar)
	_hud_ore_label = _make_hud_label(stack, "OreLabel", 14, Color(1.0, 0.78, 0.42))
	_hud_energy_label = _make_hud_label(stack, "EnergyLabel", 14, Color(0.58, 0.90, 1.0))
	_hud_status_label = _make_hud_label(stack, "StatusLabel", 13, Color(0.86, 0.90, 0.95))
	_hud_help_label = _make_hud_label(stack, "HelpLabel", 11, Color(0.62, 0.68, 0.76))
	_hud_help_label.text = "WASD move  |  E gather  |  R repair  |  Space pulse  |  F5 save  |  F9 load  |  Enter retry"


func _make_hud_label(parent: Node, label_name: String, font_size: int, color: Color) -> Label:
	var label: Label = Label.new()
	label.name = label_name
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", color)
	parent.add_child(label)
	return label


func _ensure_input_actions() -> void:
	_bind_action("move_left", [KEY_A, KEY_LEFT])
	_bind_action("move_right", [KEY_D, KEY_RIGHT])
	_bind_action("move_forward", [KEY_W, KEY_UP])
	_bind_action("move_back", [KEY_S, KEY_DOWN])
	_bind_action("gather", [KEY_E])
	_bind_action("repair", [KEY_R])
	_bind_action("pulse", [KEY_SPACE])
	_bind_action("save_game", [KEY_F5])
	_bind_action("load_game", [KEY_F9])
	_bind_action("retry", [KEY_ENTER, KEY_KP_ENTER])


func _bind_action(action_name: String, key_codes: Array) -> void:
	if not InputMap.has_action(action_name):
		InputMap.add_action(action_name)
	for key_code: int in key_codes:
		var event: InputEventKey = InputEventKey.new()
		event.physical_keycode = key_code
		InputMap.action_add_event(action_name, event)


# -----------------------------------------------------------------------------
# Run lifecycle
# -----------------------------------------------------------------------------

func start_new_game(seed_value: int = DEFAULT_SEED) -> void:
	world_seed = seed_value
	_rng = DeterministicRng.new(world_seed)
	phase = "playing"
	wave = 1
	elapsed_time = 0.0
	workshop_hp = WORKSHOP_MAX_HP
	ore = 0
	forge_energy = MAX_FORGE_ENERGY
	pulse_cooldown = 0.0
	wave_clear_timer = 0.0
	next_drone_id = 1
	boss_spawned = false
	boss_defeated = false
	_pulse_flash_timer = 0.0
	_last_message = "Defend the Windforge. Gather ore, repair, and pulse the swarm."
	if player_node != null:
		player_node.position = Vector3(0.0, PLAYER_Y, 5.5)
	_clear_drones()
	_rebuild_ore_nodes()
	_spawn_wave(1)
	_refresh_visuals()
	_update_hud()


func retry() -> void:
	start_new_game(world_seed)
	_last_message = "Defense restarted. Hold the line!"
	_update_hud()


func tick(delta: float) -> void:
	if delta <= 0.0:
		return
	_update_transient_visuals(delta)
	if not simulation_enabled or phase != "playing":
		return

	elapsed_time += delta
	pulse_cooldown = maxf(0.0, pulse_cooldown - delta)
	forge_energy = minf(MAX_FORGE_ENERGY, forge_energy + ENERGY_REGEN * delta)

	if wave_clear_timer > 0.0:
		wave_clear_timer = maxf(0.0, wave_clear_timer - delta)
		if wave_clear_timer <= 0.000001:
			wave_clear_timer = 0.0
			if wave < MAX_WAVES:
				wave += 1
				_spawn_wave(wave)
				_last_message = "Wave %d incoming. Protect the Windforge!" % wave
	else:
		_update_drones(delta)

	if phase == "playing":
		_handle_wave_cleared_if_needed()
	_update_hud()


func _update_transient_visuals(delta: float) -> void:
	if _pulse_flash_timer > 0.0:
		_pulse_flash_timer = maxf(0.0, _pulse_flash_timer - delta)
		if _pulse_flash_timer <= 0.000001 and pulse_visual != null:
			_pulse_flash_timer = 0.0
			pulse_visual.visible = false
	if forge_crystal != null:
		forge_crystal.rotate_y(delta * (0.45 + 1.1 * forge_energy / MAX_FORGE_ENERGY))


func _refresh_visuals() -> void:
	if workshop_node != null:
		workshop_node.rotation_degrees = Vector3(0.0, 0.0, 7.0 if workshop_hp <= 0.0 else 0.0)
	if pulse_visual != null:
		pulse_visual.visible = _pulse_flash_timer > 0.0
	for index: int in range(ore_nodes.size()):
		_refresh_ore_visual(index)


# -----------------------------------------------------------------------------
# Ore, workshop, and pulse gameplay actions
# -----------------------------------------------------------------------------

func move_player(direction: Vector2, distance: float) -> void:
	if direction.length_squared() <= 0.0 or distance <= 0.0 or player_node == null:
		return
	var normalized: Vector2 = direction.normalized()
	set_player_position(player_node.position + Vector3(normalized.x, 0.0, normalized.y) * distance)


func set_player_position(target: Vector3) -> void:
	if player_node == null:
		return
	player_node.position = Vector3(
			clampf(target.x, -WORLD_HALF_EXTENT, WORLD_HALF_EXTENT),
			PLAYER_Y,
			clampf(target.z, -WORLD_HALF_EXTENT, WORLD_HALF_EXTENT)
	)


func gather_nearest_ore() -> Dictionary:
	if phase != "playing":
		return {"ok": false, "error": "The run is not active.", "ore_gained": 0}
	var best_index: int = -1
	var best_distance: float = 999999.0
	for index: int in range(ore_nodes.size()):
		var item: Dictionary = ore_nodes[index]
		if int(item["remaining"]) <= 0:
			continue
		var node: Node3D = item["node"]
		var distance: float = _xz_distance(player_node.position, node.position)
		if distance <= GATHER_RANGE and distance < best_distance:
			best_distance = distance
			best_index = index
	if best_index < 0:
		_last_message = "No ore in range. Move closer to a glowing ore node."
		_update_hud()
		return {"ok": false, "error": "No ore in range.", "ore_gained": 0}

	var chosen: Dictionary = ore_nodes[best_index]
	chosen["remaining"] = int(chosen["remaining"]) - 1
	ore += GATHER_YIELD
	_refresh_ore_visual(best_index)
	_last_message = "Gathered %d ore." % GATHER_YIELD
	_update_hud()
	return {
		"ok": true,
		"ore_gained": GATHER_YIELD,
		"remaining_ore": int(chosen["remaining"]),
		"total_ore": ore,
		"message": _last_message,
	}


func repair_workshop() -> Dictionary:
	if phase != "playing":
		return {"ok": false, "error": "The run is not active.", "workshop_hp": workshop_hp}
	if workshop_hp >= WORKSHOP_MAX_HP - 0.001:
		_last_message = "Workshop is already at full integrity."
		_update_hud()
		return {"ok": false, "error": "Workshop is already full.", "workshop_hp": workshop_hp}
	if ore < REPAIR_COST:
		_last_message = "Need %d ore to repair the workshop." % REPAIR_COST
		_update_hud()
		return {"ok": false, "error": "Not enough ore.", "workshop_hp": workshop_hp}
	if _xz_distance(player_node.position, workshop_node.position) > REPAIR_RANGE:
		_last_message = "Move near the workshop to repair it."
		_update_hud()
		return {"ok": false, "error": "Too far from workshop.", "workshop_hp": workshop_hp}

	ore -= REPAIR_COST
	var before: float = workshop_hp
	workshop_hp = minf(WORKSHOP_MAX_HP, workshop_hp + REPAIR_AMOUNT)
	var repaired: float = workshop_hp - before
	_refresh_visuals()
	_last_message = "Workshop repaired by %d." % int(round(repaired))
	_update_hud()
	return {
		"ok": true,
		"ore_spent": REPAIR_COST,
		"repaired": repaired,
		"workshop_hp": workshop_hp,
		"remaining_ore": ore,
	}


func apply_workshop_damage(amount: float, source: String = "environment") -> void:
	if amount <= 0.0 or phase != "playing":
		return
	workshop_hp = maxf(0.0, workshop_hp - amount)
	if workshop_hp <= 0.0:
		phase = "lost"
		wave_clear_timer = 0.0
		_last_message = "Workshop destroyed by %s. Press Retry (Enter)." % source
		_refresh_visuals()
	else:
		_last_message = "Workshop hit by %s for %d damage." % [source, int(round(amount))]
	_update_hud()


func pulse_attack() -> Dictionary:
	if phase != "playing":
		return {"ok": false, "error": "The run is not active.", "hits": 0, "killed": 0}
	if pulse_cooldown > 0.0001:
		return {"ok": false, "error": "Pulse is cooling down.", "hits": 0, "killed": 0}
	if forge_energy + 0.0001 < PULSE_ENERGY_COST:
		return {"ok": false, "error": "Not enough forge energy.", "hits": 0, "killed": 0}

	forge_energy = maxf(0.0, forge_energy - PULSE_ENERGY_COST)
	pulse_cooldown = PULSE_COOLDOWN
	_pulse_flash_timer = PULSE_FLASH_TIME
	if pulse_visual != null:
		pulse_visual.position = Vector3(player_node.position.x, 0.18, player_node.position.z)
		pulse_visual.visible = true

	var survivors: Array = []
	var hit_count: int = 0
	var killed_count: int = 0
	for drone: Dictionary in drones:
		var node: Node3D = drone["node"]
		if _xz_distance(player_node.position, node.position) <= PULSE_RANGE + 0.0001:
			hit_count += 1
			drone["hp"] = maxf(0.0, float(drone["hp"]) - PULSE_DAMAGE)
			if float(drone["hp"]) <= 0.0001:
				killed_count += 1
				if bool(drone["is_boss"]):
					boss_defeated = true
				_destroy_node(node)
			else:
				survivors.append(drone)
		else:
			survivors.append(drone)
	drones = survivors

	_last_message = "Forge pulse hit %d, destroyed %d." % [hit_count, killed_count]
	_handle_wave_cleared_if_needed()
	_update_hud()
	return {
		"ok": true,
		"hits": hit_count,
		"killed": killed_count,
		"energy": forge_energy,
		"cooldown": pulse_cooldown,
	}


func _handle_wave_cleared_if_needed() -> void:
	if phase != "playing" or not drones.is_empty() or wave_clear_timer > 0.0:
		return
	if wave >= MAX_WAVES:
		phase = "won"
		boss_defeated = true
		wave_clear_timer = 0.0
		_last_message = "Victory! All %d waves cleared and the Windforge is secure." % MAX_WAVES
		_update_hud()
	else:
		wave_clear_timer = WAVE_CLEAR_DELAY
		_last_message = "Wave %d cleared. Brace for wave %d." % [wave, wave + 1]
		_update_hud()


# -----------------------------------------------------------------------------
# Ore nodes, drones, and wave simulation
# -----------------------------------------------------------------------------

func _rebuild_ore_nodes() -> void:
	if ore_root == null:
		ore_nodes.clear()
		return
	for child: Node in ore_root.get_children():
		_destroy_node(child)
	ore_nodes.clear()

	_layout_rng = DeterministicRng.new(world_seed + 23111)
	for index: int in range(ORE_COUNT):
		var angle: float = TAU * float(index) / float(ORE_COUNT) + _layout_rng.randf_range(-0.22, 0.22)
		var radius: float = 8.0 + _layout_rng.randf_range(0.0, 4.0)
		var position: Vector3 = Vector3(cos(angle) * radius, 0.8, sin(angle) * radius)
		var node: Node3D = Node3D.new()
		node.name = "OreNode_%d" % (index + 1)
		node.position = position
		node.rotation_degrees.y = _layout_rng.randf_range(0.0, 360.0)
		ore_root.add_child(node)
		Art.attach_mesh(node, _mesh_ore, _materials["ore"], "Crystal")
		ore_nodes.append({"id": index + 1, "remaining": ORE_MAX, "node": node})
		_refresh_ore_visual(index)


func _refresh_ore_visual(index: int) -> void:
	if index < 0 or index >= ore_nodes.size():
		return
	var item: Dictionary = ore_nodes[index]
	var node: Node3D = item["node"]
	var remaining: int = int(item["remaining"])
	node.visible = remaining > 0
	var factor: float = 0.65 + 0.35 * float(remaining) / float(ORE_MAX)
	node.scale = Vector3.ONE * factor


func _spawn_wave(wave_number: int) -> void:
	var specs: Array = []
	match wave_number:
		1:
			specs = [
				{"hp": 2.0, "boss": false, "speed": 2.3, "damage": 7.0, "interval": 0.75},
				{"hp": 2.0, "boss": false, "speed": 2.3, "damage": 7.0, "interval": 0.75},
			]
		2:
			specs = [
				{"hp": 2.0, "boss": false, "speed": 2.4, "damage": 8.0, "interval": 0.70},
				{"hp": 2.0, "boss": false, "speed": 2.4, "damage": 8.0, "interval": 0.70},
				{"hp": 2.0, "boss": false, "speed": 2.4, "damage": 8.0, "interval": 0.70},
			]
		_:
			specs = [
				{"hp": 2.0, "boss": false, "speed": 2.5, "damage": 9.0, "interval": 0.68},
				{"hp": 2.0, "boss": false, "speed": 2.5, "damage": 9.0, "interval": 0.68},
				{"hp": 8.0, "boss": true, "speed": 1.8, "damage": 14.0, "interval": 0.85},
			]

	for index: int in range(specs.size()):
		var spec: Dictionary = specs[index]
		var is_boss: bool = bool(spec["boss"])
		var angle: float = TAU * float(index) / float(specs.size()) + _rng.randf_range(-0.35, 0.35)
		var radius: float = (15.0 if is_boss else 14.0) + _rng.randf_range(-0.7, 0.7)
		var position: Vector3 = Vector3(cos(angle) * radius, 1.0, sin(angle) * radius)
		var record: Dictionary = {
			"id": next_drone_id,
			"is_boss": is_boss,
			"hp": float(spec["hp"]),
			"max_hp": float(spec["hp"]),
			"speed": float(spec["speed"]),
			"damage": float(spec["damage"]),
			"attack_interval": float(spec["interval"]),
			"attack_cooldown": 0.55 if is_boss else 0.35,
		}
		if is_boss:
			boss_spawned = true
		next_drone_id += 1
		_create_drone_node(record, position)


func _create_drone_node(record: Dictionary, position: Vector3) -> void:
	var is_boss: bool = bool(record["is_boss"])
	var node: Node3D = Node3D.new()
	node.name = "Drone_%d%s" % [int(record["id"]), "_BOSS" if is_boss else ""]
	node.position = position
	node.scale = Vector3.ONE * (1.55 if is_boss else 1.0)
	drone_root.add_child(node)
	var body_mesh: ArrayMesh = _mesh_boss if is_boss else _mesh_drone
	var body_material: Material = _materials["boss"] if is_boss else _materials["drone"]
	Art.attach_mesh(node, body_mesh, body_material, "Body")
	Art.attach_mesh(node, _mesh_drone_wing, body_material, "WingLeft", Vector3(-0.62, 0.0, 0.0), Vector3(0.9, 1.0, 1.0))
	Art.attach_mesh(node, _mesh_drone_wing, body_material, "WingRight", Vector3(0.62, 0.0, 0.0), Vector3(0.9, 1.0, 1.0))
	Art.attach_mesh(node, _mesh_ore, _materials["core"], "Core", Vector3(0.0, 0.05, 0.0), Vector3(0.45, 0.45, 0.45))

	var drone: Dictionary = {
		"id": int(record["id"]),
		"is_boss": is_boss,
		"hp": float(record["hp"]),
		"max_hp": float(record["max_hp"]),
		"speed": float(record["speed"]),
		"damage": float(record["damage"]),
		"attack_interval": float(record["attack_interval"]),
		"attack_cooldown": float(record["attack_cooldown"]),
		"node": node,
	}
	drones.append(drone)


func _update_drones(delta: float) -> void:
	for drone: Dictionary in drones:
		if phase != "playing":
			break
		var node: Node3D = drone["node"]
		drone["attack_cooldown"] = maxf(0.0, float(drone["attack_cooldown"]) - delta)
		var toward: Vector3 = Vector3(-node.position.x, 0.0, -node.position.z)
		var distance: float = toward.length()
		if distance > DRONE_ATTACK_RANGE + 0.0001:
			var step: float = minf(float(drone["speed"]) * delta, distance - DRONE_ATTACK_RANGE)
			if distance > 0.0001:
				node.position += (toward / distance) * step
		else:
			if float(drone["attack_cooldown"]) <= 0.0001:
				drone["attack_cooldown"] = float(drone["attack_interval"])
				var source_name: String = "the boss" if bool(drone["is_boss"]) else "a drone"
				apply_workshop_damage(float(drone["damage"]), source_name)
				if phase != "playing":
					break


func _clear_drones() -> void:
	drones.clear()
	if drone_root != null:
		for child: Node in drone_root.get_children():
			_destroy_node(child)


func _destroy_node(node: Node) -> void:
	if node == null or not is_instance_valid(node):
		return
	var parent: Node = node.get_parent()
	if parent != null:
		parent.remove_child(node)
	node.queue_free()


func _xz_distance(a: Vector3, b: Vector3) -> float:
	return Vector2(a.x - b.x, a.z - b.z).length()


# -----------------------------------------------------------------------------
# Save / load with strict validation
# -----------------------------------------------------------------------------

func _build_save_data() -> Dictionary:
	var ore_records: Array = []
	for item: Dictionary in ore_nodes:
		ore_records.append({
			"id": int(item["id"]),
			"remaining": int(item["remaining"]),
		})
	var drone_records: Array = []
	for drone: Dictionary in drones:
		var node: Node3D = drone["node"]
		var position: Vector3 = node.position
		drone_records.append({
			"id": int(drone["id"]),
			"is_boss": bool(drone["is_boss"]),
			"hp": float(drone["hp"]),
			"max_hp": float(drone["max_hp"]),
			"speed": float(drone["speed"]),
			"damage": float(drone["damage"]),
			"attack_interval": float(drone["attack_interval"]),
			"attack_cooldown": float(drone["attack_cooldown"]),
			"pos": [position.x, position.y, position.z],
		})
	return {
		"save_version": SAVE_VERSION,
		"seed": world_seed,
		"wave": wave,
		"phase": phase,
		"elapsed_time": elapsed_time,
		"workshop_hp": workshop_hp,
		"ore": ore,
		"forge_energy": forge_energy,
		"pulse_cooldown": pulse_cooldown,
		"wave_clear_timer": wave_clear_timer,
		"next_drone_id": next_drone_id,
		"rng_state": _rng.state,
		"boss_spawned": boss_spawned,
		"boss_defeated": boss_defeated,
		"player_pos": [player_node.position.x, player_node.position.y, player_node.position.z],
		"ore_nodes": ore_records,
		"drones": drone_records,
	}


func save_game(path: String = DEFAULT_SAVE_PATH) -> Dictionary:
	if path.is_empty():
		path = DEFAULT_SAVE_PATH
	var payload: Dictionary = _build_save_data()
	var text: String = JSON.stringify(payload, "  ", true, true)
	var file: FileAccess = FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		return {
			"ok": false,
			"path": path,
			"error": "Unable to open save path (error %d)." % FileAccess.get_open_error(),
		}
	file.store_string(text)
	file.close()
	_last_message = "Game saved."
	_update_hud()
	return {
		"ok": true,
		"path": path,
		"bytes": text.to_utf8_buffer().size(),
		"error": "",
	}


func load_game(path: String = DEFAULT_SAVE_PATH) -> Dictionary:
	if path.is_empty():
		path = DEFAULT_SAVE_PATH
	if not FileAccess.file_exists(path):
		return {"ok": false, "path": path, "error": "Save file does not exist."}
	var file: FileAccess = FileAccess.open(path, FileAccess.READ)
	if file == null:
		return {
			"ok": false,
			"path": path,
			"error": "Unable to open save path (error %d)." % FileAccess.get_open_error(),
		}
	var text: String = file.get_as_text()
	file.close()

	var parser: JSON = JSON.new()
	var parse_error: Error = parser.parse(text)
	if parse_error != OK:
		return {
			"ok": false,
			"path": path,
			"error": "Invalid JSON at line %d: %s" % [parser.get_error_line(), parser.get_error_message()],
		}
	var validation: Dictionary = _validate_save_data(parser.data)
	if not bool(validation.get("ok", false)):
		return {
			"ok": false,
			"path": path,
			"error": str(validation.get("error", "Invalid save data.")),
		}
	_apply_normalized_save(validation["data"])
	return {"ok": true, "path": path, "error": ""}


func _is_finite_number(value: Variant) -> bool:
	if typeof(value) != TYPE_INT and typeof(value) != TYPE_FLOAT:
		return false
	var number: float = float(value)
	return number == number and number > -1.0e30 and number < 1.0e30


func _int_in_range(value: Variant, minimum: int, maximum: int) -> bool:
	if not _is_finite_number(value):
		return false
	var number: float = float(value)
	if absf(number - roundf(number)) > 0.0001:
		return false
	var integer_value: int = int(roundf(number))
	return integer_value >= minimum and integer_value <= maximum


func _float_in_range(value: Variant, minimum: float, maximum: float) -> bool:
	if not _is_finite_number(value):
		return false
	var number: float = float(value)
	return number >= minimum and number <= maximum


func _validate_save_data(data: Variant) -> Dictionary:
	if typeof(data) != TYPE_DICTIONARY:
		return {"ok": false, "error": "Save root must be a JSON object."}
	var root: Dictionary = data
	var required_keys: Array = [
		"save_version", "seed", "wave", "phase", "elapsed_time", "workshop_hp",
		"ore", "forge_energy", "pulse_cooldown", "wave_clear_timer", "next_drone_id",
		"rng_state", "boss_spawned", "boss_defeated", "player_pos", "ore_nodes", "drones",
	]
	for key: String in required_keys:
		if not root.has(key):
			return {"ok": false, "error": "Missing required save field: %s." % key}

	if not _int_in_range(root["save_version"], SAVE_VERSION, SAVE_VERSION):
		return {"ok": false, "error": "Unsupported save_version."}
	if not _int_in_range(root["seed"], -2147483648, 2147483647):
		return {"ok": false, "error": "Invalid seed."}
	if not _int_in_range(root["wave"], 1, MAX_WAVES):
		return {"ok": false, "error": "Wave is outside the valid range."}
	if typeof(root["phase"]) != TYPE_STRING:
		return {"ok": false, "error": "Phase must be a string."}
	var phase_text: String = str(root["phase"])
	if not (phase_text in ["playing", "won", "lost"]):
		return {"ok": false, "error": "Unknown phase."}
	if not _float_in_range(root["elapsed_time"], 0.0, 100000000.0):
		return {"ok": false, "error": "Invalid elapsed_time."}
	if not _float_in_range(root["workshop_hp"], 0.0, WORKSHOP_MAX_HP):
		return {"ok": false, "error": "Invalid workshop_hp."}
	if not _int_in_range(root["ore"], 0, 999999):
		return {"ok": false, "error": "Invalid ore count."}
	if not _float_in_range(root["forge_energy"], 0.0, MAX_FORGE_ENERGY):
		return {"ok": false, "error": "Invalid forge_energy."}
	if not _float_in_range(root["pulse_cooldown"], 0.0, 10.0):
		return {"ok": false, "error": "Invalid pulse_cooldown."}
	if not _float_in_range(root["wave_clear_timer"], 0.0, 10.0):
		return {"ok": false, "error": "Invalid wave_clear_timer."}
	if not _int_in_range(root["next_drone_id"], 1, 1000000):
		return {"ok": false, "error": "Invalid next_drone_id."}
	if not _int_in_range(root["rng_state"], 1, 2147483646):
		return {"ok": false, "error": "Invalid rng_state."}
	if typeof(root["boss_spawned"]) != TYPE_BOOL or typeof(root["boss_defeated"]) != TYPE_BOOL:
		return {"ok": false, "error": "Boss flags must be booleans."}

	if typeof(root["player_pos"]) != TYPE_ARRAY:
		return {"ok": false, "error": "player_pos must be an array."}
	var player_values: Array = root["player_pos"]
	if player_values.size() != 3:
		return {"ok": false, "error": "player_pos must contain 3 values."}
	for value: Variant in player_values:
		if not _is_finite_number(value):
			return {"ok": false, "error": "player_pos contains a non-finite value."}
	var player_x: float = float(player_values[0])
	var player_y: float = float(player_values[1])
	var player_z: float = float(player_values[2])
	if absf(player_x) > WORLD_HALF_EXTENT + 0.01 or absf(player_z) > WORLD_HALF_EXTENT + 0.01:
		return {"ok": false, "error": "player_pos is outside the arena."}
	if player_y < -2.0 or player_y > 5.0:
		return {"ok": false, "error": "player_pos height is invalid."}

	if typeof(root["ore_nodes"]) != TYPE_ARRAY:
		return {"ok": false, "error": "ore_nodes must be an array."}
	var ore_array: Array = root["ore_nodes"]
	if ore_array.size() != ORE_COUNT:
		return {"ok": false, "error": "ore_nodes must contain %d entries." % ORE_COUNT}
	var ore_remaining: Dictionary = {}
	for entry: Variant in ore_array:
		if typeof(entry) != TYPE_DICTIONARY:
			return {"ok": false, "error": "Each ore node entry must be an object."}
		var ore_entry: Dictionary = entry
		if not ore_entry.has("id") or not ore_entry.has("remaining"):
			return {"ok": false, "error": "Ore node entry is missing id or remaining."}
		if not _int_in_range(ore_entry["id"], 1, ORE_COUNT):
			return {"ok": false, "error": "Ore node id is invalid."}
		if not _int_in_range(ore_entry["remaining"], 0, ORE_MAX):
			return {"ok": false, "error": "Ore node remaining count is invalid."}
		var ore_id: int = int(roundf(float(ore_entry["id"])))
		if ore_remaining.has(ore_id):
			return {"ok": false, "error": "Duplicate ore node id."}
		ore_remaining[ore_id] = int(roundf(float(ore_entry["remaining"])))

	if typeof(root["drones"]) != TYPE_ARRAY:
		return {"ok": false, "error": "drones must be an array."}
	var drone_array: Array = root["drones"]
	if drone_array.size() > MAX_SAVE_DRONES:
		return {"ok": false, "error": "Too many drones in save."}
	var next_id_value: int = int(roundf(float(root["next_drone_id"])))
	var seen_drone_ids: Dictionary = {}
	var normalized_drones: Array = []
	for entry: Variant in drone_array:
		if typeof(entry) != TYPE_DICTIONARY:
			return {"ok": false, "error": "Each drone entry must be an object."}
		var drone_entry: Dictionary = entry
		for drone_key: String in ["id", "is_boss", "hp", "max_hp", "speed", "damage", "attack_interval", "attack_cooldown", "pos"]:
			if not drone_entry.has(drone_key):
				return {"ok": false, "error": "Drone entry is missing %s." % drone_key}
		if not _int_in_range(drone_entry["id"], 1, 999999):
			return {"ok": false, "error": "Drone id is invalid."}
		var drone_id: int = int(roundf(float(drone_entry["id"])))
		if drone_id >= next_id_value:
			return {"ok": false, "error": "Drone id must be lower than next_drone_id."}
		if seen_drone_ids.has(drone_id):
			return {"ok": false, "error": "Duplicate drone id."}
		seen_drone_ids[drone_id] = true
		if typeof(drone_entry["is_boss"]) != TYPE_BOOL:
			return {"ok": false, "error": "Drone is_boss must be a boolean."}
		if not _float_in_range(drone_entry["max_hp"], 0.1, 50.0):
			return {"ok": false, "error": "Drone max_hp is invalid."}
		var drone_max_hp: float = float(drone_entry["max_hp"])
		if not _float_in_range(drone_entry["hp"], 0.001, drone_max_hp + 0.001):
			return {"ok": false, "error": "Drone hp is invalid."}
		if not _float_in_range(drone_entry["speed"], 0.1, 20.0):
			return {"ok": false, "error": "Drone speed is invalid."}
		if not _float_in_range(drone_entry["damage"], 0.0, 100.0):
			return {"ok": false, "error": "Drone damage is invalid."}
		if not _float_in_range(drone_entry["attack_interval"], 0.05, 5.0):
			return {"ok": false, "error": "Drone attack_interval is invalid."}
		if not _float_in_range(drone_entry["attack_cooldown"], 0.0, 10.0):
			return {"ok": false, "error": "Drone attack_cooldown is invalid."}
		if typeof(drone_entry["pos"]) != TYPE_ARRAY:
			return {"ok": false, "error": "Drone pos must be an array."}
		var drone_pos: Array = drone_entry["pos"]
		if drone_pos.size() != 3:
			return {"ok": false, "error": "Drone pos must contain 3 values."}
		for coord: Variant in drone_pos:
			if not _is_finite_number(coord):
				return {"ok": false, "error": "Drone pos contains a non-finite value."}
		var dx: float = float(drone_pos[0])
		var dy: float = float(drone_pos[1])
		var dz: float = float(drone_pos[2])
		if absf(dx) > WORLD_HALF_EXTENT + 5.0 or absf(dz) > WORLD_HALF_EXTENT + 5.0 or dy < -2.0 or dy > 5.0:
			return {"ok": false, "error": "Drone pos is outside the arena."}
		normalized_drones.append({
			"id": drone_id,
			"is_boss": bool(drone_entry["is_boss"]),
			"hp": float(drone_entry["hp"]),
			"max_hp": drone_max_hp,
			"speed": float(drone_entry["speed"]),
			"damage": float(drone_entry["damage"]),
			"attack_interval": float(drone_entry["attack_interval"]),
			"attack_cooldown": float(drone_entry["attack_cooldown"]),
			"pos": Vector3(dx, dy, dz),
		})

	if phase_text == "lost" and float(root["workshop_hp"]) > 0.001:
		return {"ok": false, "error": "Lost phase requires zero workshop_hp."}
	if phase_text == "won":
		if not normalized_drones.is_empty():
			return {"ok": false, "error": "Won phase cannot contain active drones."}
		if int(roundf(float(root["wave"]))) != MAX_WAVES:
			return {"ok": false, "error": "Won phase requires wave 3."}

	return {
		"ok": true,
		"error": "",
		"data": {
			"seed": int(roundf(float(root["seed"]))),
			"wave": int(roundf(float(root["wave"]))),
			"phase": phase_text,
			"elapsed_time": float(root["elapsed_time"]),
			"workshop_hp": float(root["workshop_hp"]),
			"ore": int(roundf(float(root["ore"]))),
			"forge_energy": float(root["forge_energy"]),
			"pulse_cooldown": float(root["pulse_cooldown"]),
			"wave_clear_timer": float(root["wave_clear_timer"]),
			"next_drone_id": next_id_value,
			"rng_state": int(roundf(float(root["rng_state"]))),
			"boss_spawned": bool(root["boss_spawned"]),
			"boss_defeated": bool(root["boss_defeated"]),
			"player_pos": Vector3(player_x, player_y, player_z),
			"ore_remaining": ore_remaining,
			"drones": normalized_drones,
		},
	}


func _apply_normalized_save(saved: Dictionary) -> void:
	_clear_drones()
	world_seed = int(saved["seed"])
	wave = int(saved["wave"])
	phase = str(saved["phase"])
	elapsed_time = float(saved["elapsed_time"])
	workshop_hp = float(saved["workshop_hp"])
	ore = int(saved["ore"])
	forge_energy = float(saved["forge_energy"])
	pulse_cooldown = float(saved["pulse_cooldown"])
	wave_clear_timer = float(saved["wave_clear_timer"])
	next_drone_id = int(saved["next_drone_id"])
	boss_spawned = bool(saved["boss_spawned"])
	boss_defeated = bool(saved["boss_defeated"])
	_pulse_flash_timer = 0.0
	player_node.position = saved["player_pos"]

	if _rng == null:
		_rng = DeterministicRng.new(world_seed)
	_rng.state = int(saved["rng_state"])

	_rebuild_ore_nodes()
	var remaining_map: Dictionary = saved["ore_remaining"]
	for index: int in range(ore_nodes.size()):
		var ore_id: int = int(ore_nodes[index]["id"])
		ore_nodes[index]["remaining"] = int(remaining_map.get(ore_id, 0))
		_refresh_ore_visual(index)

	for record: Dictionary in saved["drones"]:
		_create_drone_node(record, record["pos"])

	_refresh_visuals()
	_last_message = "Save loaded. Hold the Windforge!"
	_update_hud()


# -----------------------------------------------------------------------------
# State hash, mesh statistics, and HUD data
# -----------------------------------------------------------------------------

func _milli(value: float) -> int:
	return int(roundf(value * 1000.0))


func get_state_snapshot() -> Dictionary:
	var ore_snapshot: Array = []
	for item: Dictionary in ore_nodes:
		ore_snapshot.append([int(item["id"]), int(item["remaining"])])

	var drone_snapshot: Array = []
	for drone: Dictionary in drones:
		var node: Node3D = drone["node"]
		var position: Vector3 = node.position
		drone_snapshot.append([
			int(drone["id"]),
			1 if bool(drone["is_boss"]) else 0,
			_milli(float(drone["hp"])),
			_milli(float(drone["max_hp"])),
			_milli(float(drone["speed"])),
			_milli(float(drone["damage"])),
			_milli(float(drone["attack_interval"])),
			_milli(float(drone["attack_cooldown"])),
			_milli(position.x),
			_milli(position.y),
			_milli(position.z),
		])

	var snapshot: Dictionary = {
		"save_version": SAVE_VERSION,
		"seed": world_seed,
		"wave": wave,
		"phase": phase,
		"elapsed_ms": _milli(elapsed_time),
		"workshop_hp_milli": _milli(workshop_hp),
		"ore": ore,
		"forge_energy_milli": _milli(forge_energy),
		"pulse_cooldown_milli": _milli(pulse_cooldown),
		"wave_clear_timer_milli": _milli(wave_clear_timer),
		"next_drone_id": next_drone_id,
		"rng_state": int(_rng.state) if _rng != null else 0,
		"boss_spawned": boss_spawned,
		"boss_defeated": boss_defeated,
		"player_milli": [
			_milli(player_node.position.x),
			_milli(player_node.position.y),
			_milli(player_node.position.z),
		],
		"ore_states": ore_snapshot,
		"drones": drone_snapshot,
	}
	return snapshot


func get_state_hash() -> String:
	return JSON.stringify(get_state_snapshot(), "", true).sha256_text()


func _count_mesh_vertices(mesh: Mesh) -> int:
	var total: int = 0
	for surface_index: int in range(mesh.get_surface_count()):
		var arrays: Array = mesh.surface_get_arrays(surface_index)
		if arrays.size() > Mesh.ARRAY_VERTEX:
			var vertices: Variant = arrays[Mesh.ARRAY_VERTEX]
			if vertices != null:
				total += vertices.size()
	return total


func get_procedural_mesh_stats() -> Dictionary:
	var stack: Array = [self]
	var instance_count: int = 0
	var unique_counts: Dictionary = {}
	var instance_vertex_total: int = 0
	var zero_vertex_meshes: int = 0
	var non_array_meshes: int = 0

	while not stack.is_empty():
		var node: Node = stack.pop_back()
		for child: Node in node.get_children():
			stack.append(child)
		if node is MeshInstance3D:
			var mesh_instance: MeshInstance3D = node
			if mesh_instance.mesh == null:
				continue
			instance_count += 1
			var mesh: Mesh = mesh_instance.mesh
			var mesh_id: int = mesh.get_instance_id()
			if not unique_counts.has(mesh_id):
				var vertex_count: int = _count_mesh_vertices(mesh)
				unique_counts[mesh_id] = vertex_count
				instance_vertex_total += vertex_count
				if vertex_count <= 0:
					zero_vertex_meshes += 1
				if not (mesh is ArrayMesh):
					non_array_meshes += 1
			else:
				instance_vertex_total += int(unique_counts[mesh_id])

	var unique_vertex_total: int = 0
	for key: Variant in unique_counts.keys():
		unique_vertex_total += int(unique_counts[key])

	return {
		"mesh_instance_count": instance_count,
		"unique_mesh_count": unique_counts.size(),
		"unique_vertex_total": unique_vertex_total,
		"instance_vertex_total": instance_vertex_total,
		"zero_vertex_meshes": zero_vertex_meshes,
		"non_array_meshes": non_array_meshes,
	}


func get_hud_state() -> Dictionary:
	var boss_alive: bool = false
	for drone: Dictionary in drones:
		if bool(drone["is_boss"]):
			boss_alive = true
			break
	return {
		"title": GAME_TITLE,
		"phase": phase,
		"wave": wave,
		"max_waves": MAX_WAVES,
		"workshop_hp": workshop_hp,
		"workshop_max_hp": WORKSHOP_MAX_HP,
		"ore": ore,
		"forge_energy": forge_energy,
		"forge_energy_max": MAX_FORGE_ENERGY,
		"pulse_ready": phase == "playing" and pulse_cooldown <= 0.0001 and forge_energy + 0.0001 >= PULSE_ENERGY_COST,
		"drones_remaining": drones.size(),
		"boss_alive": boss_alive,
		"is_boss_wave": wave == MAX_WAVES,
		"boss_defeated": boss_defeated,
		"message": _last_message,
		"elapsed_time": elapsed_time,
		"player_position": [player_node.position.x, player_node.position.y, player_node.position.z],
	}


func _update_hud() -> void:
	if hud_layer == null:
		return
	var state: Dictionary = get_hud_state()
	if _hud_wave_label != null:
		_hud_wave_label.text = "WAVE %d / %d%s" % [
			int(state["wave"]),
			int(state["max_waves"]),
			"  [BOSS]" if bool(state["is_boss_wave"]) else "",
		]
	if _hud_workshop_label != null:
		_hud_workshop_label.text = "Workshop integrity: %d / %d" % [
			int(ceil(float(state["workshop_hp"]))),
			int(state["workshop_max_hp"]),
		]
	if _hud_workshop_bar != null:
		_hud_workshop_bar.max_value = float(state["workshop_max_hp"])
		_hud_workshop_bar.value = float(state["workshop_hp"])
	if _hud_ore_label != null:
		_hud_ore_label.text = "Ore: %d   |   Enemies: %d" % [
			int(state["ore"]),
			int(state["drones_remaining"]),
		]
	if _hud_energy_label != null:
		_hud_energy_label.text = "Forge pulse energy: %d / %d%s" % [
			int(floor(float(state["forge_energy"]))),
			int(state["forge_energy_max"]),
			"  READY" if bool(state["pulse_ready"]) else "",
		]
	if _hud_status_label != null:
		var phase_text: String = str(state["phase"]).to_upper()
		_hud_status_label.text = "%s - %s" % [phase_text, str(state["message"])]
