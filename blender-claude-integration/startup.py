"""
Blender 启动脚本
将此文件放在 Blender 脚本目录中自动运行

位置：
macOS: ~/Library/Application Support/Blender/4.5/scripts/startup/
或者: /Applications/Blender.app/Contents/Resources/4.5/scripts/startup/
"""

import bpy
import addon_utils

def register():
    """启动时自动执行"""
    # 自动启用 BlenderMCP
    try:
        addon_utils.enable("addon", default_set=True, persistent=True)
        print("✅ BlenderMCP 自动启用")
    except:
        pass  # 插件可能已启用

if __name__ == "__main__":
    register()