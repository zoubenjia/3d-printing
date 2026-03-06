import bpy
import math

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建城堡主体
bpy.ops.mesh.primitive_cube_add(size=4, location=(0, 0, 2))
castle_base = bpy.context.active_object
castle_base.name = "城堡主体"
castle_base.scale[2] = 1.5  # 拉高

# 创建四个塔楼
tower_positions = [(4, 4, 3), (-4, 4, 3), (4, -4, 3), (-4, -4, 3)]
for i, pos in enumerate(tower_positions):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=8,  # 8边形（低多边形风格）
        radius=1.2,
        depth=8,
        location=pos
    )
    tower = bpy.context.active_object
    tower.name = f"塔楼_{i+1}"
    
    # 塔顶
    bpy.ops.mesh.primitive_cone_add(
        vertices=8,
        radius1=1.5,
        depth=2,
        location=(pos[0], pos[1], pos[2] + 5)
    )
    roof = bpy.context.active_object
    roof.name = f"塔顶_{i+1}"

# 创建城墙
wall_specs = [
    ((0, 5, 1.5), (6, 0.5, 3)),   # 前墙
    ((0, -5, 1.5), (6, 0.5, 3)),  # 后墙
    ((5, 0, 1.5), (0.5, 6, 3)),   # 右墙
    ((-5, 0, 1.5), (0.5, 6, 3)),  # 左墙
]

for i, (loc, scale) in enumerate(wall_specs):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    wall = bpy.context.active_object
    wall.name = f"城墙_{i+1}"
    wall.scale = scale

# 创建大门
bpy.ops.mesh.primitive_cube_add(location=(0, 5, 1))
gate = bpy.context.active_object
gate.name = "城门"
gate.scale = (1.5, 0.2, 2)

# 创建地面
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
ground = bpy.context.active_object
ground.name = "地面"

# 创建简单的石头材质
stone_mat = bpy.data.materials.new(name="石头材质")
stone_mat.use_nodes = True
bsdf = stone_mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (0.4, 0.35, 0.3, 1)
bsdf.inputs['Roughness'].default_value = 0.9

# 应用材质到所有城堡部件
for obj in bpy.data.objects:
    if "城堡" in obj.name or "塔" in obj.name or "城墙" in obj.name or "城门" in obj.name:
        obj.data.materials.append(stone_mat)

# 添加太阳光
bpy.ops.object.light_add(type='SUN', location=(5, 5, 10))
sun = bpy.context.active_object
sun.name = "太阳"
sun.data.energy = 2
sun.rotation_euler = (math.radians(45), math.radians(-45), 0)

print("🏰 低多边形城堡创建完成！")