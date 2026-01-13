# 截图悬浮工具使用指南

## 快速开始

1. **安装依赖**：
   ```bash
   pip install -r requirements.txt
   ```

2. **启动应用**：
   ```bash
   python run.py
   ```
   或者双击 [start.bat](./start.bat) 文件

3. **开始截图**：
   - 按下 `Ctrl+Shift+S` 开始截图
   - 拖拽鼠标选择截图区域
   - 释放鼠标完成截图

## 功能介绍

### 截图功能
- 按 `Ctrl+Shift+S` 启动截图模式
- 在屏幕上拖拽鼠标选择截图区域
- 截图完成后图片会悬浮在原始位置

### 悬浮窗口控制
- **拖拽移动**：点击并拖拽悬浮图片到任意位置
- **隐藏窗口**：按 `ESC` 键隐藏当前悬浮窗口
- **系统托盘**：程序常驻系统托盘，右键可选择截图或退出

### 自定义配置
编辑 [config.json](./config.json) 文件可自定义以下选项：
- 截图快捷键
- 退出快捷键
- 窗口透明度
- 是否始终保持置顶

## 常见问题

### 权限问题
如果截图功能无法正常工作，请尝试：
1. 以管理员身份运行程序
2. 检查系统截图权限设置

### 依赖库安装失败
如果安装依赖时出现问题，请尝试：
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 程序占用资源过高
本程序内存占用较低，如果发现异常高资源占用，请检查是否有多个实例运行。

## 高级用法

### 打包为独立程序
使用 [build.bat](./build.bat) 文件可以将程序打包为独立的exe文件：
```bash
build.bat
```

打包后的程序位于 `dist/` 目录下，可以在没有安装Python的环境中运行。

### 自定义快捷键
修改 [config.json](./config.json) 中的 `screenshot_hotkey` 和 `exit_hotkey` 字段来自定义快捷键：
```json
{
  "screenshot_hotkey": "ctrl+alt+a",
  "exit_hotkey": "f1"
}
```

支持的快捷键组合包括：
- `ctrl`、`alt`、`shift` 等修饰键
- 字母键：`a` 到 `z`
- 数字键：`0` 到 `9`
- 功能键：`f1` 到 `f12`
- 特殊键：`esc`、`space`、`enter` 等

## 故障排除

### 截图窗口不显示
- 检查 [config.json](./config.json) 中的 `window_transparency` 是否设置为合理值（0.0-1.0）
- 确认 `always_on_top` 设置为 `true`

### 快捷键不起作用
- 确保没有其他程序占用了相同的快捷键
- 检查配置文件中的快捷键格式是否正确

### 程序无法启动
- 确认已安装所有依赖库
- 检查Python版本是否符合要求（3.6+）