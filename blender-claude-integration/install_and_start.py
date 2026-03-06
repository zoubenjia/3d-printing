#!/usr/bin/env python3
"""
在 Blender 中运行此脚本来安装并启动 MCP 服务器
直接在 Blender 的文本编辑器中粘贴运行
"""

import bpy
import sys
import os

# 添加插件路径
addon_path = '/Users/zoubenjia/personal-projects/3d/blender-claude-integration'
if addon_path not in sys.path:
    sys.path.insert(0, addon_path)

print("=" * 50)
print("安装 BlenderMCP 插件")
print("=" * 50)

# 清理旧的注册
try:
    # 尝试注销旧的类
    if hasattr(bpy.types, 'BLENDERMCP_OT_StartServer'):
        bpy.utils.unregister_class(bpy.types.BLENDERMCP_OT_StartServer)
    if hasattr(bpy.types, 'BLENDERMCP_OT_StopServer'):
        bpy.utils.unregister_class(bpy.types.BLENDERMCP_OT_StopServer)
    if hasattr(bpy.types, 'BLENDERMCP_PT_Panel'):
        bpy.utils.unregister_class(bpy.types.BLENDERMCP_PT_Panel)
    print("✅ 清理旧的注册")
except:
    print("⏭️  没有旧的注册需要清理")

# 导入并重新加载模块
try:
    import importlib
    if 'addon' in sys.modules:
        importlib.reload(sys.modules['addon'])
        print("✅ 重新加载 addon 模块")
    else:
        import addon
        print("✅ 导入 addon 模块")
except Exception as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

# 注册插件
try:
    addon.register()
    print("✅ 插件注册成功")
except Exception as e:
    print(f"❌ 注册失败: {e}")
    import traceback
    traceback.print_exc()

# 检查面板是否注册
if hasattr(bpy.types, 'BLENDERMCP_PT_Panel'):
    print("✅ UI 面板已注册")
else:
    print("❌ UI 面板未注册")

# 自动启动服务器
try:
    # 停止旧服务器
    if hasattr(bpy.types.Scene, '_blendermcp_server'):
        old_server = bpy.types.Scene._blendermcp_server
        if old_server and old_server.running:
            old_server.stop()
            print("✅ 停止旧服务器")
    
    # 创建并启动新服务器
    from addon import BlenderMCPServer
    server = BlenderMCPServer()
    server.start()
    bpy.types.Scene._blendermcp_server = server
    print("✅ MCP 服务器已启动在 localhost:9876")
    
except Exception as e:
    print(f"❌ 启动服务器失败: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 50)
print("🎉 安装完成！")
print("=" * 50)
print("\n使用说明：")
print("1. 按 N 键打开/关闭侧边栏")
print("2. 找到 'BlenderMCP' 标签")
print("3. 服务器应该已经在运行")
print("\n如果看不到面板：")
print("1. 确保在 3D 视图窗口")
print("2. 按 N 键显示侧边栏")
print("3. 查找 BlenderMCP 标签")