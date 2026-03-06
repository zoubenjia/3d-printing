#!/usr/bin/env python3
"""
测试 Blender MCP 命令
"""

import socket
import json
import time

def send_blender_command(code):
    """发送 Python 代码到 Blender 执行"""
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 9876))
    
    # 构建命令
    command = {
        "command": "execute_code",
        "code": code
    }
    
    # 发送
    message = json.dumps(command) + '\n'
    client.send(message.encode())
    
    # 接收响应
    response = client.recv(8192).decode()
    client.close()
    
    return response

# 测试命令集
print("🎨 开始测试 Blender 命令...")
print("-" * 50)

# 1. 清空场景
print("1️⃣ 清空场景...")
code1 = """
import bpy
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
print("场景已清空")
"""
result = send_blender_command(code1)
print(f"   结果: {result[:100]}")

time.sleep(1)

# 2. 创建立方体
print("\n2️⃣ 创建红色立方体...")
code2 = """
import bpy

# 创建立方体
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
cube.name = "红色立方体"

# 创建红色材质
mat = bpy.data.materials.new(name="红色")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (1, 0, 0, 1)

# 应用材质
cube.data.materials.append(mat)
print("红色立方体已创建")
"""
result = send_blender_command(code2)
print(f"   结果: {result[:100]}")

time.sleep(1)

# 3. 创建球体
print("\n3️⃣ 创建金属球体...")
code3 = """
import bpy

# 创建球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(3, 0, 1))
sphere = bpy.context.active_object
sphere.name = "金属球"

# 创建金属材质
mat = bpy.data.materials.new(name="金属")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (0.7, 0.7, 0.8, 1)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.2

sphere.data.materials.append(mat)
print("金属球体已创建")
"""
result = send_blender_command(code3)
print(f"   结果: {result[:100]}")

time.sleep(1)

# 4. 添加灯光
print("\n4️⃣ 添加灯光...")
code4 = """
import bpy
import math

# 添加点光源
bpy.ops.object.light_add(type='POINT', location=(5, 5, 5))
light = bpy.context.active_object
light.name = "主灯光"
light.data.energy = 1000

# 添加环境光
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10))
sun = bpy.context.active_object
sun.name = "太阳光"
sun.data.energy = 2
sun.rotation_euler = (math.radians(45), math.radians(-45), 0)

print("灯光已添加")
"""
result = send_blender_command(code4)
print(f"   结果: {result[:100]}")

print("\n" + "-" * 50)
print("✅ 测试完成！请查看 Blender 窗口中的场景")
print("🎯 场景应该包含：")
print("   - 一个红色立方体")
print("   - 一个金属球体")
print("   - 灯光照明")