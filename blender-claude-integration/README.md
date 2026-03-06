# Blender + Claude AI 整合项目 🎨🤖

> 使用自然语言控制 Blender 3D 建模的 AI 整合方案

## 项目概述

本项目实现了 Blender 和 Claude AI 的无缝整合，让您可以通过自然语言指令来创建和操作 3D 模型。基于 BlenderMCP (Model Context Protocol) 技术，提供双向通信能力。

## ✨ 功能特性

- 🗣️ **自然语言建模** - 用中文或英文描述你想要的 3D 模型
- 🎨 **智能材质系统** - 自动生成和应用材质
- 🌍 **场景管理** - 快速创建复杂场景
- 🔧 **Python 脚本执行** - 直接运行 Blender Python 代码
- 📦 **资源集成** - 访问 Poly Haven 的 HDRI、纹理和模型

## 📁 项目结构

```
blender-claude-integration/
├── addon.py           # Blender 插件文件
├── 安装指南.md        # 详细安装步骤
├── 使用示例.md        # 使用案例和代码示例
├── test_connection.py # 连接测试脚本
└── README.md         # 项目说明文档
```

## 🚀 快速开始

### 系统要求

- ✅ macOS (已测试) / Windows / Linux
- ✅ Python 3.10+ 
- ✅ Blender 3.0+
- ✅ Claude Desktop 应用
- ✅ uv 包管理器

### 安装步骤

1. **克隆或下载项目**
   ```bash
   cd ~/personal-projects/3d/blender-claude-integration
   ```

2. **安装 Blender 插件**
   - 打开 Blender
   - Edit → Preferences → Add-ons
   - Install → 选择 `addon.py`
   - 启用 "Blender MCP" 插件

3. **配置 Claude Desktop**
   - 配置文件已自动创建
   - 重启 Claude Desktop

4. **测试连接**
   ```bash
   python3 test_connection.py
   ```

## 💡 使用示例

### 基础命令
```
"创建一个红色的立方体"
"添加一个金属球体"
"创建一个低多边形的树"
```

### 复杂场景
```
"创建一个中世纪城堡场景，包括主楼、塔楼、护城河和吊桥"
```

### Python 脚本
```python
# 批量创建物体
for i in range(10):
    bpy.ops.mesh.primitive_cube_add(location=(i*2, 0, 0))
```

## 🛠️ 故障排除

| 问题 | 解决方案 |
|------|----------|
| 看不到 Blender 工具 | 重启 Claude Desktop |
| 连接失败 | 确保 Blender 插件已启动服务器 |
| 命令无响应 | 检查 Blender 控制台错误信息 |

## 📚 文档

- [安装指南](./安装指南.md) - 详细的安装和配置步骤
- [使用示例](./使用示例.md) - 实用示例和最佳实践
- [BlenderMCP 官方仓库](https://github.com/ahujasid/blender-mcp)

## ⚠️ 安全提示

- BlenderMCP 允许执行任意 Python 代码
- 请仅在受信任的环境中使用
- 定期备份您的 Blender 项目
- 避免执行未知来源的脚本

## 🤝 贡献

欢迎提交问题报告和功能建议！

## 📄 许可证

本项目基于 BlenderMCP 开源项目，遵循其原始许可条款。

## 🙏 致谢

- [BlenderMCP](https://github.com/ahujasid/blender-mcp) - 原始项目作者 Siddharth Ahuja
- [Anthropic Claude](https://claude.ai) - AI 模型提供
- [Blender Foundation](https://www.blender.org) - 3D 软件

---

**项目维护者**: Benjia Zou  
**创建日期**: 2025-09-01  
**版本**: 1.0.0