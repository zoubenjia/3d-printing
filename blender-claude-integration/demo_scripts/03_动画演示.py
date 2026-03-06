import bpy
import math

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建中心球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 2))
center_sphere = bpy.context.active_object
center_sphere.name = "中心球"

# 创建发光材质
glow_mat = bpy.data.materials.new(name="发光材质")
glow_mat.use_nodes = True
bsdf = glow_mat.node_tree.nodes["Principled BSDF"]
emission = glow_mat.node_tree.nodes.new(type='ShaderNodeEmission')
emission.inputs['Color'].default_value = (0.5, 0.8, 1, 1)  # 蓝色发光
emission.inputs['Strength'].default_value = 5

# 连接节点
material_output = glow_mat.node_tree.nodes['Material Output']
glow_mat.node_tree.links.new(emission.outputs['Emission'], material_output.inputs['Surface'])
center_sphere.data.materials.append(glow_mat)

# 创建围绕的小立方体
orbit_cubes = []
for i in range(6):
    angle = (math.pi * 2 / 6) * i
    x = math.cos(angle) * 3
    y = math.sin(angle) * 3
    
    bpy.ops.mesh.primitive_cube_add(size=0.5, location=(x, y, 2))
    cube = bpy.context.active_object
    cube.name = f"轨道立方体_{i}"
    orbit_cubes.append(cube)
    
    # 创建彩色材质
    mat = bpy.data.materials.new(name=f"彩色材质_{i}")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    # 彩虹色
    hue = i / 6
    bsdf.inputs['Base Color'].default_value = (
        abs(math.sin(hue * math.pi * 2)),
        abs(math.sin((hue + 0.33) * math.pi * 2)),
        abs(math.sin((hue + 0.66) * math.pi * 2)),
        1
    )
    cube.data.materials.append(mat)

# 设置动画
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 120

# 中心球体缩放动画
center_sphere.scale = (1, 1, 1)
center_sphere.keyframe_insert(data_path="scale", frame=1)
center_sphere.scale = (1.5, 1.5, 1.5)
center_sphere.keyframe_insert(data_path="scale", frame=60)
center_sphere.scale = (1, 1, 1)
center_sphere.keyframe_insert(data_path="scale", frame=120)

# 立方体旋转动画
for i, cube in enumerate(orbit_cubes):
    # 清除位置关键帧
    cube.animation_data_clear()
    
    # 创建围绕中心的动画
    for frame in range(1, 121):
        scene.frame_set(frame)
        angle = (math.pi * 2 / 6) * i + (frame / 120) * math.pi * 2
        x = math.cos(angle) * 3
        y = math.sin(angle) * 3
        cube.location = (x, y, 2)
        cube.keyframe_insert(data_path="location", frame=frame)
        
        # 自转
        cube.rotation_euler = (0, 0, frame * 0.1)
        cube.keyframe_insert(data_path="rotation_euler", frame=frame)

# 添加相机
bpy.ops.object.camera_add(location=(7, -7, 5))
camera = bpy.context.active_object
camera.name = "动画相机"
camera.rotation_euler = (math.radians(60), 0, math.radians(45))

# 设置为活动相机
scene.camera = camera

# 添加环境光
bpy.ops.object.light_add(type='AREA', location=(0, 0, 8))
light = bpy.context.active_object
light.name = "环境光"
light.data.energy = 100
light.data.size = 10

print("🎬 动画场景创建完成！")
print("按空格键播放动画")