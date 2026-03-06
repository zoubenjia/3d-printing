#!/bin/bash

echo "🔍 Claude Desktop + Blender 集成验证"
echo "===================================="

# 1. 检查 Claude Desktop
echo -n "1. Claude Desktop: "
if [ -d "/Applications/Claude.app" ]; then
    echo "✅ 已安装"
else
    echo "❌ 未找到"
fi

# 2. 检查配置文件
echo -n "2. MCP 配置文件: "
CONFIG="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
if [ -f "$CONFIG" ]; then
    echo "✅ 存在"
    echo "   内容:"
    cat "$CONFIG" | python3 -m json.tool
else
    echo "❌ 未找到"
fi

# 3. 检查 Blender
echo -n "3. Blender 应用: "
if [ -d "/Applications/Blender.app" ]; then
    echo "✅ 已安装"
else
    echo "❌ 未找到"
fi

# 4. 检查 MCP 服务器
echo -n "4. MCP 服务器 (9876): "
nc -z localhost 9876 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ 运行中"
else
    echo "❌ 未运行"
fi

# 5. 检查 uvx
echo -n "5. uvx 命令: "
if command -v uvx &> /dev/null; then
    echo "✅ 可用"
    uvx --version
else
    echo "❌ 未安装"
fi

echo ""
echo "===================================="
echo "📝 如果所有项目都是 ✅，请："
echo "1. 重启 Claude Desktop"
echo "2. 在 Claude Desktop 中查看工具图标"
echo "3. 测试 Blender 命令"