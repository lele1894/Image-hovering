# 截图悬浮工具

一个轻量级的Python截图工具，支持框选截图、图片悬浮显示、拖拽移动和置顶功能，常驻系统托盘。

## 功能特性

- 使用快捷键快速框选截图（默认：Ctrl+Shift+S）
- 截图后图片悬浮在原始坐标位置
- 支持拖拽移动图片到任意位置
- 图片始终保持在最上层
- 程序常驻系统托盘
- 可自定义快捷键和透明度

## 快捷键

- `Ctrl+Shift+S` - 开始截图
- `ESC` - 隐藏主窗口

## 配置文件

程序会自动生成 [config.json](./config.json) 文件，可修改以下配置：

```json
{
  "screenshot_hotkey": "ctrl+shift+s",  // 截图快捷键
  "exit_hotkey": "esc",                 // 隐藏主窗口快捷键
  "window_transparency": 1.0,           // 窗口透明度 (0.0-1.0)
  "always_on_top": true                 // 是否始终保持置顶
}
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行程序

```bash
python run.py
```

或使用批处理文件：

```bash
start.bat
```

## 使用方法

1. 启动程序
2. 程序会常驻系统托盘
3. 按 `Ctrl+Shift+S` 开始截图 或 右键托盘图标选择截图
4. 拖拽鼠标选择截图区域
5. 截图后图片会显示在原始坐标位置
6. 点击并拖拽图片到任意位置
7. 右键托盘图标选择退出程序

## 打包为EXE

可以使用提供的 [build.bat](./build.bat) 文件将程序打包为独立的exe文件：

```bash
build.bat
```

## 系统要求

- Windows 7 或更高版本
- Python 3.6 或更高版本
- 以下Python库：
  - mss
  - Pillow
  - keyboard
  - pyautogui
  - pystray

## 作者

lele1894 - [GitHub](https://github.com/lele1894)

## 许可证

此项目采用 MIT 许可证 - 查看 [LICENSE](./LICENSE) 文件了解详情