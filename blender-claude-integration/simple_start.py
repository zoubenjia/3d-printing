"""
简单启动脚本 - 直接在 Blender 文本编辑器中运行
"""

import bpy
import socket
import json
import threading
import traceback

print("=" * 50)
print("🚀 启动 BlenderMCP 服务器")
print("=" * 50)

class SimpleBlenderMCPServer:
    def __init__(self):
        self.host = 'localhost'
        self.port = 9876
        self.running = False
        self.socket = None
        self.thread = None
    
    def start(self):
        if self.running:
            print("服务器已在运行")
            return
            
        try:
            # 创建 socket
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.socket.bind((self.host, self.port))
            self.socket.listen(1)
            self.socket.settimeout(1.0)
            
            self.running = True
            
            # 启动线程
            self.thread = threading.Thread(target=self._server_loop)
            self.thread.daemon = True
            self.thread.start()
            
            print(f"✅ 服务器启动成功: {self.host}:{self.port}")
            
        except Exception as e:
            print(f"❌ 启动失败: {e}")
            if "[Errno 48]" in str(e) or "Address already in use" in str(e):
                print("💡 端口已被占用，可能服务器已在运行")
    
    def _server_loop(self):
        while self.running:
            try:
                client, addr = self.socket.accept()
                print(f"客户端连接: {addr}")
                threading.Thread(target=self._handle_client, args=(client,), daemon=True).start()
            except socket.timeout:
                continue
            except Exception as e:
                if self.running:
                    print(f"服务器错误: {e}")
    
    def _handle_client(self, client):
        try:
            data = client.recv(8192)
            command = json.loads(data.decode())
            
            # 处理命令
            response = self._execute_command(command)
            client.send(json.dumps(response).encode())
            
        except Exception as e:
            error_resp = {"status": "error", "message": str(e)}
            try:
                client.send(json.dumps(error_resp).encode())
            except:
                pass
        finally:
            client.close()
    
    def _execute_command(self, command):
        # 支持两种协议
        cmd_type = command.get("type") or command.get("method")
        params = command.get("params", {})
        
        if cmd_type in ["execute_code", "execute_blender_code"]:
            code = params.get("code", "")
            try:
                # 在主线程执行
                exec_globals = {"bpy": bpy}
                exec(code, exec_globals)
                return {"status": "success", "output": "代码执行成功"}
            except Exception as e:
                return {"status": "error", "message": str(e)}
        
        return {"status": "error", "message": f"Unknown command: {cmd_type}"}

# 停止旧服务器
try:
    if hasattr(bpy.types.Scene, '_simple_mcp_server'):
        old = bpy.types.Scene._simple_mcp_server
        if old and old.running:
            old.running = False
            if old.socket:
                old.socket.close()
            print("✅ 已停止旧服务器")
except:
    pass

# 启动新服务器
try:
    server = SimpleBlenderMCPServer()
    server.start()
    bpy.types.Scene._simple_mcp_server = server
except Exception as e:
    print(f"❌ 错误: {e}")
    traceback.print_exc()

print("\n" + "=" * 50)
print("💡 使用说明：")
print("1. 服务器运行在 localhost:9876")
print("2. 可以接收 execute_code 和 execute_blender_code 命令")
print("3. 支持 type 和 method 两种协议格式")
print("\n测试命令：")
print("python3 test_connection.py")