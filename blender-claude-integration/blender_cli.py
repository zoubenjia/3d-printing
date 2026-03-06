#!/usr/bin/env python3
"""
Blender CLI - 命令行控制 Blender
直接从终端执行 Blender 命令
"""

import subprocess
import sys
import os
import argparse

BLENDER_PATH = "/Applications/Blender.app/Contents/MacOS/Blender"

def run_python_in_blender(code, background=True):
    """在 Blender 中执行 Python 代码"""
    
    # 创建临时 Python 文件
    temp_file = "temp_blender_script.py"
    with open(temp_file, 'w') as f:
        f.write(code)
    
    try:
        # 构建命令
        cmd = [BLENDER_PATH]
        if background:
            cmd.append("--background")
        cmd.extend(["--python", temp_file])
        
        # 执行
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("错误:", result.stderr)
            
    finally:
        # 清理
        if os.path.exists(temp_file):
            os.remove(temp_file)

def create_basic_scene():
    """创建基础场景"""
    code = """
import bpy

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建立方体
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object

# 创建材质
mat = bpy.data.materials.new(name="Red")
mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs['Base Color'].default_value = (1, 0, 0, 1)
cube.data.materials.append(mat)

# 创建球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(3, 0, 1))

# 创建地板
bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))

# 保存文件
bpy.ops.wm.save_as_mainfile(filepath="/tmp/basic_scene.blend")
print("✅ 场景已创建并保存到 /tmp/basic_scene.blend")
"""
    run_python_in_blender(code)

def create_animation():
    """创建动画"""
    code = """
import bpy
import math

# 清空场景
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 创建动画球体
bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 2))
sphere = bpy.context.active_object

# 设置关键帧
sphere.location = (0, 0, 2)
sphere.keyframe_insert(data_path="location", frame=1)

sphere.location = (5, 0, 2)
sphere.keyframe_insert(data_path="location", frame=50)

sphere.location = (0, 0, 5)
sphere.keyframe_insert(data_path="location", frame=100)

# 设置动画范围
bpy.context.scene.frame_end = 100

print("✅ 动画创建完成（100帧）")
"""
    run_python_in_blender(code)

def render_image():
    """渲染图像"""
    code = """
import bpy

# 设置渲染引擎
bpy.context.scene.render.engine = 'CYCLES'
bpy.context.scene.cycles.samples = 10  # 快速预览

# 渲染设置
bpy.context.scene.render.resolution_x = 800
bpy.context.scene.render.resolution_y = 600
bpy.context.scene.render.filepath = '/tmp/render.png'

# 执行渲染
bpy.ops.render.render(write_still=True)
print("✅ 图像已渲染到 /tmp/render.png")
"""
    run_python_in_blender(code)

def main():
    parser = argparse.ArgumentParser(description='Blender CLI 工具')
    parser.add_argument('command', choices=['scene', 'animation', 'render', 'custom'],
                       help='要执行的命令')
    parser.add_argument('--code', help='自定义 Python 代码')
    parser.add_argument('--gui', action='store_true', help='显示 GUI')
    
    args = parser.parse_args()
    
    if args.command == 'scene':
        print("🎨 创建基础场景...")
        create_basic_scene()
    elif args.command == 'animation':
        print("🎬 创建动画...")
        create_animation()
    elif args.command == 'render':
        print("📸 渲染图像...")
        render_image()
    elif args.command == 'custom' and args.code:
        print("🔧 执行自定义代码...")
        run_python_in_blender(args.code, background=not args.gui)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("""
Blender CLI 工具 - 使用方法：

创建基础场景:
  python3 blender_cli.py scene

创建动画:
  python3 blender_cli.py animation

渲染图像:
  python3 blender_cli.py render

执行自定义代码:
  python3 blender_cli.py custom --code "import bpy; print(bpy.app.version_string)"

显示 GUI:
  python3 blender_cli.py scene --gui
        """)
    else:
        main()