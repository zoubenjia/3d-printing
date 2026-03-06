#!/bin/bash

echo "🔍 Blender + Claude 配置检查"
echo "================================"

# 检查 Blender
echo -n "✓ Blender 安装: "
if [ -d "/Applications/Blender.app" ]; then
    echo "✅ 已安装"
else
    echo "❌ 未找到"
fi

# 检查插件文件
echo -n "✓ 插件文件 (addon.py): "
if [ -f "addon.py" ]; then
    echo "✅ 存在"
else
    echo "❌ 未找到"
fi

# 检查 Claude 配置
echo -n "✓ Claude Desktop 配置: "
CONFIG_FILE="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
if [ -f "$CONFIG_FILE" ]; then
    echo "✅ 已配置"
    echo "  配置内容:"
    cat "$CONFIG_FILE" | python3 -m json.tool | head -10
else
    echo "❌ 未配置"
fi

# 检查 MCP 服务器
echo -n "✓ MCP 服务器 (端口 9876): "
if nc -z localhost 9876 2>/dev/null; then
    echo "✅ 正在运行！"
else
    echo "❌ 未运行"
    echo ""
    echo "  ⚠️  请在 Blender 中启动服务器："
    echo "     1. 打开 Blender"
    echo "     2. 按 N 键打开侧边栏"
    echo "     3. 找到 BlenderMCP 标签"
    echo "     4. 点击 'Start Server'"
fi

echo ""
echo "================================"
echo "📝 使用方法："
echo ""
echo "1. 确保上述所有项目都是 ✅"
echo "2. 在 Claude Desktop 中输入自然语言命令"
echo "3. 例如：'创建一个红色的立方体'"
echo ""
echo "如果看不到 Blender 工具："
echo "- 重启 Claude Desktop"
echo "- 确保 MCP 服务器在运行"