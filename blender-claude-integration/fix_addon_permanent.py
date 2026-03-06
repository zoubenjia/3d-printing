"""
永久启用 BlenderMCP 插件的完整解决方案
在 Blender 中运行这个脚本一次
"""

import bpy
import addon_utils
import os

def fix_blender_mcp_permanent():
    """完整修复插件自动禁用问题"""
    
    print("=" * 50)
    print("🔧 BlenderMCP 永久启用修复工具")
    print("=" * 50)
    
    # 1. 查找插件
    addon_module = None
    addon_found = False
    
    print("\n1️⃣ 查找插件...")
    for mod in addon_utils.modules():
        if mod.bl_info.get('name') == 'Blender MCP':
            addon_module = mod.__name__
            addon_found = True
            print(f"   ✅ 找到插件: {addon_module}")
            break
    
    if not addon_found:
        print("   ❌ 插件未安装！请先安装 addon.py")
        return False
    
    # 2. 启用插件（使用 default_set=True 确保保存）
    print("\n2️⃣ 启用插件...")
    try:
        # 先禁用（如果已启用）
        try:
            addon_utils.disable(addon_module)
        except:
            pass
        
        # 重新启用并设为默认
        addon_utils.enable(addon_module, default_set=True, persistent=True)
        print("   ✅ 插件已启用")
    except Exception as e:
        print(f"   ⚠️ {e}")
    
    # 3. 保存用户偏好
    print("\n3️⃣ 保存用户偏好...")
    bpy.ops.wm.save_userpref()
    print("   ✅ 偏好设置已保存")
    
    # 4. 保存启动文件
    print("\n4️⃣ 保存启动文件...")
    bpy.ops.wm.save_homefile()
    print("   ✅ 启动文件已保存")
    
    # 5. 验证
    print("\n5️⃣ 验证设置...")
    
    # 检查是否在用户偏好中
    prefs = bpy.context.preferences
    addons = prefs.addons
    
    if addon_module in addons:
        print("   ✅ 插件已在用户偏好中")
    else:
        print("   ⚠️ 插件未在用户偏好中")
    
    print("\n" + "=" * 50)
    print("✨ 完成！BlenderMCP 现在应该会自动启用")
    print("📝 请重启 Blender 测试")
    print("=" * 50)
    
    return True

# 运行修复
if __name__ == "__main__":
    fix_blender_mcp_permanent()