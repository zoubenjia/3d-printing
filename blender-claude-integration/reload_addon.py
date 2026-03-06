#!/usr/bin/env python3
"""
重新加载 Blender MCP 插件
"""

import socket
import json

def reload_addon():
    """发送重新加载插件的命令"""
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 9876))
    
    # 使用 execute_code 命令（这是插件原生支持的）
    command = {
        "type": "execute_code",
        "params": {
            "code": """
import bpy
import sys
import importlib

# 重新加载插件模块
addon_path = '/Users/zoubenjia/personal-projects/3d/blender-claude-integration'
if addon_path not in sys.path:
    sys.path.append(addon_path)

# 先禁用插件
try:
    bpy.ops.preferences.addon_disable(module='blender_mcp')
except:
    pass

# 重新导入模块
if 'addon' in sys.modules:
    importlib.reload(sys.modules['addon'])
else:
    import addon

# 重新注册
try:
    addon.register()
    print("✅ 插件已重新加载并注册")
except Exception as e:
    print(f"❌ 注册失败: {e}")

# 重启服务器
try:
    # 停止旧服务器
    if hasattr(bpy.types.Scene, '_blendermcp_server'):
        old_server = bpy.types.Scene._blendermcp_server
        if old_server and old_server.running:
            old_server.stop()
    
    # 启动新服务器
    from addon import BlenderMCPServer
    server = BlenderMCPServer()
    server.start()
    bpy.types.Scene._blendermcp_server = server
    print("✅ MCP 服务器已重启")
except Exception as e:
    print(f"❌ 服务器重启失败: {e}")
    
print("🎉 插件重新加载完成！")
"""
        }
    }
    
    message = json.dumps(command)
    client.send(message.encode())
    
    response = client.recv(8192).decode()
    client.close()
    
    return json.loads(response)

print("🔄 重新加载 Blender MCP 插件...")
print("=" * 50)

try:
    result = reload_addon()
    if result.get("status") == "success":
        print("✅ 命令发送成功")
        if result.get("output"):
            print("\n输出：")
            print(result["output"])
    else:
        print(f"❌ 失败: {result.get('message')}")
except Exception as e:
    print(f"❌ 错误: {e}")
    print("\n请确保：")
    print("1. Blender 正在运行")
    print("2. MCP 插件已启用")
    print("3. 服务器已启动")

print("\n" + "=" * 50)
print("💡 提示：")
print("如果重新加载失败，请在 Blender 中手动：")
print("1. 打开脚本编辑器")
print("2. 打开并运行 addon.py")
print("3. 在侧边栏重新启动服务器")