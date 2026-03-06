# 🔧 永久启用 BlenderMCP 插件 - 完整解决方案

## 问题原因
Blender 插件需要正确保存到用户偏好设置才能永久启用。

## 解决方法（按顺序尝试）

### 方法 1：手动保存偏好（最简单）
1. 打开 Blender
2. Edit → Preferences → Add-ons
3. 搜索并勾选 "Blender MCP"
4. **关键步骤**：
   - 点击左下角 **☰** 菜单
   - 选择 **"Save Preferences"**
   - 或者：点击 **"Auto-Save Preferences"** 复选框
5. 重启 Blender 测试

### 方法 2：运行修复脚本
1. 打开 Blender
2. 切换到 Scripting 工作区
3. Text → Open → 选择 `fix_addon_permanent.py`
4. 点击 **Run Script**
5. 重启 Blender 测试

### 方法 3：命令行永久安装
在终端运行：
```bash
/Applications/Blender.app/Contents/MacOS/Blender --background --python - << 'EOF'
import bpy
import addon_utils

# 安装插件
bpy.ops.preferences.addon_install(filepath="/Users/zoubenjia/personal-projects/3d/blender-claude-integration/addon.py")

# 启用插件
addon_utils.enable("addon", default_set=True, persistent=True)

# 保存偏好
bpy.ops.wm.save_userpref()

# 保存启动文件
bpy.ops.wm.save_homefile()

print("✅ BlenderMCP 已永久安装")
bpy.ops.wm.quit_blender()
EOF
```

### 方法 4：创建快捷方式
创建一个 Blender 启动脚本，每次启动时自动启用：

1. 创建文件 `~/start_blender.sh`:
```bash
#!/bin/bash
/Applications/Blender.app/Contents/MacOS/Blender --python-expr "import addon_utils; addon_utils.enable('addon')"
```

2. 使其可执行：
```bash
chmod +x ~/start_blender.sh
```

3. 使用这个脚本启动 Blender

## 验证是否成功

重启 Blender 后：
1. Edit → Preferences → Add-ons
2. 搜索 "MCP"
3. 应该看到 "Blender MCP" 已经勾选 ✅

## 故障排除

### 如果还是不行：
1. **检查 Blender 版本**：确保是 3.0 以上
2. **检查权限**：确保有写入权限到 `~/Library/Application Support/Blender/`
3. **清理旧配置**：
   ```bash
   rm -rf ~/Library/Application Support/Blender/4.5/config/userpref.blend
   ```
4. **重新安装插件**：删除后重新安装

### 自动启用选项
在 Preferences 窗口中，确保勾选了：
- ✅ **Auto-Save Preferences**（自动保存偏好）

这样每次更改插件设置都会自动保存。

## 最终解决方案

如果以上都不行，可以在 Blender 的 Text Editor 中创建一个脚本，设为启动时运行：
1. 在 Text Editor 中新建文本
2. 粘贴以下代码：
   ```python
   import addon_utils
   addon_utils.enable("addon")
   ```
3. 勾选 **"Register"** 复选框（文本编辑器顶部）
4. 保存 Blend 文件为默认启动文件

---
更新日期：2025-09-01