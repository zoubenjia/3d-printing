"""
自动启用 BlenderMCP 插件并保存设置
在 Blender Python 控制台中运行一次即可
"""

import bpy
import addon_utils

def permanently_enable_blender_mcp():
    """永久启用 BlenderMCP 插件"""
    
    # 插件名称
    addon_name = "addon"  # 这是 addon.py 的模块名
    
    # 检查插件是否已安装
    is_installed = False
    for mod in addon_utils.modules():
        if mod.bl_info['name'] == 'Blender MCP':
            is_installed = True
            addon_name = mod.__name__
            break
    
    if not is_installed:
        print("❌ BlenderMCP 插件未安装")
        print("请先安装 addon.py 文件")
        return False
    
    # 启用插件
    try:
        addon_utils.enable(addon_name, default_set=True, persistent=True)
        print(f"✅ 启用插件: {addon_name}")
    except Exception as e:
        print(f"⚠️ 插件可能已启用: {e}")
    
    # 保存用户偏好设置
    bpy.ops.wm.save_userpref()
    print("✅ 用户偏好已保存")
    
    # 保存启动文件（可选）
    bpy.ops.wm.save_homefile()
    print("✅ 启动文件已保存")
    
    print("\n🎉 BlenderMCP 将在每次启动时自动启用！")
    return True

# 执行
if __name__ == "__main__":
    permanently_enable_blender_mcp()