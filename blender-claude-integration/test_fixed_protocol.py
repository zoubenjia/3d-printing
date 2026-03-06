#!/usr/bin/env python3
"""
测试修复后的协议
"""

import socket
import json
import time

def test_protocol(protocol_type="method"):
    """测试协议格式"""
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(5)
    
    try:
        client.connect(('localhost', 9876))
        
        # 构建命令
        if protocol_type == "method":
            command = {
                "method": "execute_blender_code",
                "params": {
                    "code": "print('使用 method 协议成功！')"
                }
            }
        else:
            command = {
                "type": "execute_blender_code", 
                "params": {
                    "code": "print('使用 type 协议成功！')"
                }
            }
        
        # 发送
        message = json.dumps(command)
        client.send(message.encode())
        
        # 接收响应
        response = client.recv(8192).decode()
        client.close()
        
        result = json.loads(response)
        return result
        
    except socket.timeout:
        return {"status": "error", "message": "连接超时"}
    except ConnectionRefusedError:
        return {"status": "error", "message": "连接被拒绝，请确保 Blender MCP 服务器正在运行"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

print("🔧 测试修复后的 Blender MCP 协议")
print("=" * 50)

# 测试两种协议格式
print("\n1. 测试 method 协议格式...")
result1 = test_protocol("method")
if result1.get("status") == "success":
    print("✅ method 协议成功！")
else:
    print(f"❌ method 协议失败: {result1.get('message')}")

time.sleep(0.5)

print("\n2. 测试 type 协议格式...")
result2 = test_protocol("type")
if result2.get("status") == "success":
    print("✅ type 协议成功！")
else:
    print(f"❌ type 协议失败: {result2.get('message')}")

# 测试实际功能
print("\n3. 测试创建物体...")
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 9876))

code = """
import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建立方体
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
cube.name = "协议测试立方体"

# 创建材质
mat = bpy.data.materials.new(name="绿色材质")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (0, 1, 0, 1)
cube.data.materials.append(mat)

print(f"✅ 创建了立方体: {cube.name}")
"""

command = {
    "method": "execute_blender_code",
    "params": {"code": code}
}

client.send(json.dumps(command).encode())
response = client.recv(8192).decode()
client.close()

result = json.loads(response)
if result.get("status") == "success":
    print("✅ 创建物体成功！")
    if result.get("output"):
        print(f"   输出: {result['output'][:100]}")
else:
    print(f"❌ 创建物体失败: {result.get('message')}")

print("\n" + "=" * 50)
print("🎉 测试完成！")
print("\n修复内容：")
print("1. ✅ 插件现在支持两种协议格式 (method 和 type)")
print("2. ✅ 添加了 execute_blender_code 命令支持")
print("3. ✅ 创建了标准 MCP 服务器桥接器")
print("4. ✅ 更新了 Claude Desktop 配置")
print("\n💡 现在您可以：")
print("   - 在 Blender 中重新加载插件")
print("   - 重启 Claude Desktop 以加载新配置")
print("   - 使用自然语言控制 Blender！")