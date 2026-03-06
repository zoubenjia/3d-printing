import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建一个立方体
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
cube.name = "演示立方体"

# 创建红色材质
mat = bpy.data.materials.new(name="红色材质")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (1, 0, 0, 1)  # 红色

# 应用材质
cube.data.materials.append(mat)

# 添加一个球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(3, 0, 1))
sphere = bpy.context.active_object
sphere.name = "演示球体"

# 创建金属材质
mat_metal = bpy.data.materials.new(name="金属材质")
mat_metal.use_nodes = True
bsdf_metal = mat_metal.node_tree.nodes["Principled BSDF"]
bsdf_metal.inputs['Base Color'].default_value = (0.7, 0.7, 0.8, 1)
bsdf_metal.inputs['Metallic'].default_value = 1.0
bsdf_metal.inputs['Roughness'].default_value = 0.2

sphere.data.materials.append(mat_metal)

# 添加地板
bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
floor = bpy.context.active_object
floor.name = "地板"

print("✅ 基础场景创建完成！")