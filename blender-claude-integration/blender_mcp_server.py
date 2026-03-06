#!/usr/bin/env python3
"""
Blender MCP Server
标准 MCP 协议实现，用于连接 Claude Desktop
"""

import json
import sys
import socket
import threading
import time
from typing import Any, Dict

class BlenderMCPBridge:
    """Blender MCP 桥接器"""
    
    def __init__(self, host='localhost', port=9876):
        self.host = host
        self.port = port
        
    def execute_in_blender(self, code: str) -> Dict[str, Any]:
        """发送代码到 Blender 执行"""
        try:
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.settimeout(5)
            client.connect((self.host, self.port))
            
            # 使用 Blender 插件期望的格式
            command = {
                "type": "execute_blender_code",
                "params": {
                    "code": code
                }
            }
            
            message = json.dumps(command)
            client.send(message.encode())
            
            # 接收响应
            response = client.recv(65536).decode()
            client.close()
            
            return json.loads(response)
            
        except socket.error as e:
            return {
                "status": "error",
                "message": f"连接失败: {str(e)}. 请确保 Blender 已启动并且 MCP 服务器正在运行。"
            }
        except json.JSONDecodeError as e:
            return {
                "status": "error", 
                "message": f"响应解析失败: {str(e)}"
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"未知错误: {str(e)}"
            }

def main():
    """MCP 服务器主循环"""
    bridge = BlenderMCPBridge()
    
    # 输出 MCP 初始化消息
    print(json.dumps({
        "jsonrpc": "2.0",
        "id": 0,
        "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {
                "tools": {
                    "listChanged": False
                }
            },
            "serverInfo": {
                "name": "blender-mcp",
                "version": "1.0.0"
            }
        }
    }), flush=True)
    
    # 主循环
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
                
            request = json.loads(line)
            method = request.get("method", "")
            params = request.get("params", {})
            request_id = request.get("id")
            
            # 处理 MCP 协议方法
            if method == "tools/list":
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "tools": [
                            {
                                "name": "execute_blender_code",
                                "description": "在 Blender 中执行 Python 代码",
                                "inputSchema": {
                                    "type": "object",
                                    "properties": {
                                        "code": {
                                            "type": "string",
                                            "description": "要执行的 Python 代码"
                                        }
                                    },
                                    "required": ["code"]
                                }
                            }
                        ]
                    }
                }
                
            elif method == "tools/call":
                tool_name = params.get("name")
                tool_params = params.get("arguments", {})
                
                if tool_name == "execute_blender_code":
                    code = tool_params.get("code", "")
                    result = bridge.execute_in_blender(code)
                    
                    response = {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "result": {
                            "content": [
                                {
                                    "type": "text",
                                    "text": json.dumps(result, ensure_ascii=False)
                                }
                            ]
                        }
                    }
                else:
                    response = {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "error": {
                            "code": -32601,
                            "message": f"Unknown tool: {tool_name}"
                        }
                    }
                    
            else:
                # 未知方法
                if request_id:
                    response = {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "error": {
                            "code": -32601,
                            "message": f"Method not found: {method}"
                        }
                    }
                else:
                    continue
                    
            print(json.dumps(response), flush=True)
            
        except json.JSONDecodeError:
            continue
        except Exception as e:
            if request_id:
                error_response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {
                        "code": -32603,
                        "message": str(e)
                    }
                }
                print(json.dumps(error_response), flush=True)

if __name__ == "__main__":
    main()