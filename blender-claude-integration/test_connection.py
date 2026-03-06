#!/usr/bin/env python3
"""
BlenderMCP 连接测试脚本
用于验证 Blender 和 Claude 的连接是否正常
"""

import socket
import json
import time

def test_blender_connection(host='localhost', port=9876):
    """测试与 Blender MCP 服务器的连接"""
    
    print("🔍 测试 BlenderMCP 连接...")
    print(f"   目标: {host}:{port}")
    
    try:
        # 创建 socket 连接
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(5)  # 5秒超时
        
        # 尝试连接
        print("   尝试连接...")
        client.connect((host, port))
        print("✅ 连接成功！")
        
        # 发送测试命令
        test_command = {
            "method": "execute_blender_code",
            "params": {
                "code": "import bpy\nprint(f'Blender {bpy.app.version_string} - 连接测试成功！')"
            }
        }
        
        print("   发送测试命令...")
        message = json.dumps(test_command) + '\n'
        client.send(message.encode())
        
        # 接收响应
        response = client.recv(4096).decode()
        print("✅ 收到响应:")
        print(f"   {response[:200]}")  # 只显示前200个字符
        
        client.close()
        print("\n🎉 BlenderMCP 连接测试通过！")
        return True
        
    except socket.timeout:
        print("❌ 连接超时！请确保：")
        print("   1. Blender 已打开")
        print("   2. BlenderMCP 插件已启用")
        print("   3. 服务器已启动（在 Blender 侧边栏点击 'Start Server'）")
        return False
        
    except ConnectionRefusedError:
        print("❌ 连接被拒绝！请确保：")
        print("   1. Blender MCP 服务器正在运行")
        print("   2. 端口 9876 未被占用")
        print("   3. 防火墙允许本地连接")
        return False
        
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return False

def check_prerequisites():
    """检查前置条件"""
    import subprocess
    
    print("📋 检查前置条件...")
    
    # 检查 Python 版本
    import sys
    python_version = sys.version_info
    if python_version >= (3, 10):
        print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        print(f"❌ Python 版本过低: {python_version.major}.{python_version.minor}")
        return False
    
    # 检查 uv
    try:
        result = subprocess.run(['uv', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ uv 已安装: {result.stdout.strip()}")
        else:
            print("❌ uv 未安装")
            return False
    except FileNotFoundError:
        print("❌ uv 未安装")
        return False
    
    # 检查 Blender
    blender_path = "/Applications/Blender.app/Contents/MacOS/Blender"
    try:
        result = subprocess.run([blender_path, '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✅ {version_line}")
        else:
            print("❌ Blender 未找到")
            return False
    except FileNotFoundError:
        print("❌ Blender 未安装在默认位置")
        return False
    
    return True

def main():
    """主函数"""
    print("=" * 50)
    print("BlenderMCP 连接测试工具")
    print("=" * 50)
    print()
    
    # 检查前置条件
    if not check_prerequisites():
        print("\n⚠️  请先安装所有必需的组件")
        return
    
    print()
    
    # 测试连接
    test_blender_connection()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)

if __name__ == "__main__":
    main()