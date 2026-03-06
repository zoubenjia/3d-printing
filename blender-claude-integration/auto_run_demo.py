#!/usr/bin/env python3
"""
自动在 Blender 中运行演示脚本
使用方法：在 Blender 外部运行此脚本
"""

import subprocess
import os

# Blender 路径
BLENDER_PATH = "/Applications/Blender.app/Contents/MacOS/Blender"

# 演示脚本路径
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_SCRIPT = os.path.join(SCRIPT_DIR, "demo_scripts", "01_基础物体.py")

# 创建 Blender Python 脚本来运行演示
blender_script = f"""
import bpy
import sys

# 添加脚本目录到路径
sys.path.append(r'{SCRIPT_DIR}')

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 执行演示脚本
exec(open(r'{DEMO_SCRIPT}').read())

print("✅ 演示脚本执行完成！")
"""

# 保存临时脚本
temp_script = os.path.join(SCRIPT_DIR, "temp_runner.py")
with open(temp_script, 'w') as f:
    f.write(blender_script)

# 运行 Blender 并执行脚本
print("🚀 启动 Blender 并运行演示...")
print(f"   脚本: {DEMO_SCRIPT}")
print("-" * 50)

try:
    # 使用 --python 参数在启动时运行脚本
    cmd = [BLENDER_PATH, "--python", temp_script]
    subprocess.run(cmd)
except Exception as e:
    print(f"❌ 错误: {e}")
finally:
    # 清理临时文件
    if os.path.exists(temp_script):
        os.remove(temp_script)

print("-" * 50)
print("🏁 完成！")