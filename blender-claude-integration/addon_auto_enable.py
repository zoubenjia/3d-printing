"""
修改版 addon.py 的头部
将这段代码添加到 addon.py 的开头，使其自动保存偏好
"""

# 在 addon.py 的 register() 函数中添加：
def register():
    """注册插件时自动保存偏好"""
    # ... 原有的注册代码 ...
    
    # 自动保存偏好设置
    import bpy
    bpy.ops.wm.save_userpref()
    print("BlenderMCP: 偏好设置已自动保存")

# 或者创建一个包装脚本
import bpy
import sys
import os

# 添加插件路径
addon_path = "/Users/zoubenjia/personal-projects/3d/blender-claude-integration"
if addon_path not in sys.path:
    sys.path.append(addon_path)

# 导入并注册插件
try:
    import addon
    addon.register()
    
    # 保存偏好
    bpy.ops.wm.save_userpref()
    print("✅ BlenderMCP 已注册并保存")
except Exception as e:
    print(f"❌ 错误: {e}")