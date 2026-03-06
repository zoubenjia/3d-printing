#!/bin/bash
# Blender 控制脚本 - 在命令行中控制 Blender

function blender_cmd() {
    python3 -c "
import socket
import json

code = '''$1'''
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect(('localhost', 9876))
    command = {'method': 'execute_blender_code', 'params': {'code': code}}
    client.send((json.dumps(command) + '\\n').encode())
    response = client.recv(8192).decode()
    print(response)
except Exception as e:
    print(f'错误: {e}')
finally:
    client.close()
"
}

case "$1" in
    cube)
        echo "🎲 创建立方体..."
        blender_cmd "import bpy; bpy.ops.mesh.primitive_cube_add(location=(0,0,1))"
        ;;
    sphere)
        echo "⚪ 创建球体..."
        blender_cmd "import bpy; bpy.ops.mesh.primitive_uv_sphere_add(location=(0,0,1))"
        ;;
    clear)
        echo "🗑️ 清空场景..."
        blender_cmd "import bpy; bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()"
        ;;
    *)
        echo "Blender 控制命令："
        echo "  ./blender_control.sh cube    - 创建立方体"
        echo "  ./blender_control.sh sphere  - 创建球体"  
        echo "  ./blender_control.sh clear   - 清空场景"
        ;;
esac