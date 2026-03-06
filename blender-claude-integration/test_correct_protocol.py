#!/usr/bin/env python3
"""
使用正确的协议测试 Blender MCP
"""

import socket
import json

def execute_in_blender(code):
    """使用正确的协议格式发送代码到 Blender"""
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 9876))
    
    # 使用正确的协议格式
    command = {
        "method": "execute_blender_code",
        "params": {
            "code": code
        }
    }
    
    # 发送
    message = json.dumps(command) + '\n'
    client.send(message.encode())
    
    # 接收响应
    response = client.recv(8192).decode()
    client.close()
    
    try:
        result = json.loads(response)
        if result.get("status") == "success":
            print(f"✅ 成功: {result.get('output', '完成')[:200]}")
        else:
            print(f"❌ 错误: {result.get('message', '未知错误')}")
    except:
        print(f"📝 原始响应: {response[:200]}")
    
    return response

print("🎨 测试 Blender MCP 正确协议")
print("=" * 50)

# 测试 1：简单打印
print("\n1. 测试连接...")
execute_in_blender("print('Hello from Blender!')")

# 测试 2：创建立方体
print("\n2. 创建立方体...")
code = """
import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建立方体
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
cube.name = "测试立方体"

# 创建材质
mat = bpy.data.materials.new(name="红色材质")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (1, 0, 0, 1)
cube.data.materials.append(mat)

print(f"创建了立方体: {cube.name}")
"""
execute_in_blender(code)

# 测试 3：创建多个物体
print("\n3. 创建场景...")
code = """
import bpy
import math

# 创建球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(3, 0, 1))
sphere = bpy.context.active_object
sphere.name = "金属球"

# 金属材质
mat = bpy.data.materials.new(name="金属")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.2
sphere.data.materials.append(mat)

# 创建地板
bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
floor = bpy.context.active_object
floor.name = "地板"

# 添加灯光
bpy.ops.object.light_add(type='SUN', location=(5, 5, 10))
sun = bpy.context.active_object
sun.data.energy = 2

print(f"场景创建完成！物体数量: {len(bpy.data.objects)}")
"""
execute_in_blender(code)

print("\n" + "=" * 50)
print("✅ 测试完成！请查看 Blender 窗口")
print("\n💡 现在您可以在 Claude Desktop 中使用自然语言了！")
print("   例如：'创建一个蓝色的圆环'")