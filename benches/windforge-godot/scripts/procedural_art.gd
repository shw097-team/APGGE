extends RefCounted
## Procedural mesh and material builders. No imported art or external resources.


static func make_material(
		albedo: Color,
		emission: Color = Color(0.0, 0.0, 0.0),
		emission_energy: float = 0.0,
		metallic: float = 0.15,
		roughness: float = 0.62
) -> StandardMaterial3D:
	var material: StandardMaterial3D = StandardMaterial3D.new()
	material.albedo_color = albedo
	material.metallic = metallic
	material.roughness = roughness
	material.cull_mode = BaseMaterial3D.CULL_DISABLED
	if emission_energy > 0.0:
		material.emission_enabled = true
		material.emission = emission
		material.emission_energy_multiplier = emission_energy
	return material


static func _commit_arrays(vertices: PackedVector3Array, normals: PackedVector3Array) -> ArrayMesh:
	var arrays: Array = []
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX] = vertices
	arrays[Mesh.ARRAY_NORMAL] = normals
	var mesh: ArrayMesh = ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
	return mesh


static func _append_quad(
		vertices: PackedVector3Array,
		normals: PackedVector3Array,
		normal: Vector3,
		a: Vector3,
		b: Vector3,
		c: Vector3,
		d: Vector3
) -> void:
	for point: Vector3 in [a, b, c, a, c, d]:
		vertices.append(point)
		normals.append(normal)


static func build_box(size: Vector3) -> ArrayMesh:
	var half: Vector3 = size * 0.5
	var vertices: PackedVector3Array = PackedVector3Array()
	var normals: PackedVector3Array = PackedVector3Array()
	# +X / -X
	_append_quad(vertices, normals, Vector3.RIGHT,
			Vector3(half.x, -half.y, -half.z), Vector3(half.x, half.y, -half.z),
			Vector3(half.x, half.y, half.z), Vector3(half.x, -half.y, half.z))
	_append_quad(vertices, normals, Vector3.LEFT,
			Vector3(-half.x, -half.y, half.z), Vector3(-half.x, half.y, half.z),
			Vector3(-half.x, half.y, -half.z), Vector3(-half.x, -half.y, -half.z))
	# +Y / -Y
	_append_quad(vertices, normals, Vector3.UP,
			Vector3(-half.x, half.y, half.z), Vector3(half.x, half.y, half.z),
			Vector3(half.x, half.y, -half.z), Vector3(-half.x, half.y, -half.z))
	_append_quad(vertices, normals, Vector3.DOWN,
			Vector3(-half.x, -half.y, -half.z), Vector3(half.x, -half.y, -half.z),
			Vector3(half.x, -half.y, half.z), Vector3(-half.x, -half.y, half.z))
	# +Z / -Z
	_append_quad(vertices, normals, Vector3.BACK,
			Vector3(-half.x, -half.y, half.z), Vector3(half.x, -half.y, half.z),
			Vector3(half.x, half.y, half.z), Vector3(-half.x, half.y, half.z))
	_append_quad(vertices, normals, Vector3.FORWARD,
			Vector3(half.x, -half.y, -half.z), Vector3(-half.x, -half.y, -half.z),
			Vector3(-half.x, half.y, -half.z), Vector3(half.x, half.y, -half.z))
	return _commit_arrays(vertices, normals)


static func build_crystal(radius: float, height: float, sides: int = 6) -> ArrayMesh:
	var side_count: int = maxi(3, sides)
	var vertices: PackedVector3Array = PackedVector3Array()
	var normals: PackedVector3Array = PackedVector3Array()
	var top: Vector3 = Vector3(0.0, height * 0.5, 0.0)
	var bottom: Vector3 = Vector3(0.0, -height * 0.5, 0.0)
	for index: int in range(side_count):
		var a0: float = TAU * float(index) / float(side_count)
		var a1: float = TAU * float(index + 1) / float(side_count)
		var p0: Vector3 = Vector3(cos(a0) * radius, 0.0, sin(a0) * radius)
		var p1: Vector3 = Vector3(cos(a1) * radius, 0.0, sin(a1) * radius)
		# Upper facet.
		var upper_normal: Vector3 = (p1 - top).cross(p0 - top).normalized()
		if upper_normal.y < 0.0:
			upper_normal = -upper_normal
		for point: Vector3 in [top, p0, p1]:
			vertices.append(point)
			normals.append(upper_normal)
		# Lower facet.
		var lower_normal: Vector3 = (p0 - bottom).cross(p1 - bottom).normalized()
		if lower_normal.y > 0.0:
			lower_normal = -lower_normal
		for point: Vector3 in [bottom, p1, p0]:
			vertices.append(point)
			normals.append(lower_normal)
	return _commit_arrays(vertices, normals)


static func attach_mesh(
		parent: Node3D,
		mesh: Mesh,
		material: Material,
		node_name: String,
		local_position: Vector3 = Vector3.ZERO,
		local_scale: Vector3 = Vector3.ONE,
		rotation_degrees_value: Vector3 = Vector3.ZERO
) -> MeshInstance3D:
	var instance: MeshInstance3D = MeshInstance3D.new()
	instance.name = node_name
	instance.mesh = mesh
	instance.material_override = material
	instance.position = local_position
	instance.scale = local_scale
	instance.rotation_degrees = rotation_degrees_value
	parent.add_child(instance)
	return instance
