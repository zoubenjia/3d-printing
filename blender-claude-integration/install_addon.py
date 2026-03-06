#!/usr/bin/env python3
"""
自动安装 BlenderMCP 插件的脚本
在 Blender 的 Python 控制台中运行
"""

# 这个脚本需要在 Blender 内部运行
# 复制以下代码到 Blender 的 Python Console

import bpy
import os
import sys

def install_blender_mcp():
    """安装并启用 BlenderMCP 插件"""
    
    # 插件文件路径
    addon_path = os.path.expanduser("~/personal-projects/3d/blender-claude-integration/addon.py")
    
    if not os.path.exists(addon_path):
        print(f"❌ 找不到插件文件: {addon_path}")
        return False
    
    print(f"📦 安装插件: {addon_path}")
    
    # 安装插件
    bpy.ops.preferences.addon_install(filepath=addon_path)
    
    # 启用插件
    bpy.ops.preferences.addon_enable(module="addon")
    
    # 保存用户设置
    bpy.ops.wm.save_userpref()
    
    print("✅ BlenderMCP 插件已安装并启用！")
    print("📍 现在按 N 键打开侧边栏，找到 BlenderMCP 标签")
    
    return True

# 如果在 Blender 中运行
if __name__ == "__main__":
    install_blender_mcp()