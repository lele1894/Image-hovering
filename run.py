import sys
import os
# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import ScreenshotApp

def main():
    try:
        app = ScreenshotApp()
        print("截图工具已启动!")
        print("快捷键:")
        print("  - Ctrl+Shift+S : 开始截图")
        print("  - ESC : 隐藏主窗口")
        print("功能:")
        print("  - 框选截图后图片会悬浮在原始坐标位置")
        print("  - 可以拖拽图片到任意位置")
        print("  - 图片始终保持在最上层")
        print("  - 程序常驻系统托盘")
        print("-" * 40)
        app.run()
    except KeyboardInterrupt:
        print("\n程序已退出")
    except SystemExit:
        # 正常退出，不显示错误
        pass
    except Exception as e:
        print(f"程序出错: {e}")
        input("按回车键退出...")

if __name__ == "__main__":
    main()