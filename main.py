import sys
import os
import mss
import tkinter as tk
from PIL import Image, ImageTk
import keyboard
import pyautogui
import threading
import time
import json
import logging
from tkinter import Menu
import pystray
from pystray import MenuItem as item

# 禁用mss库的日志输出
logging.getLogger("mss").setLevel(logging.CRITICAL)

class ScreenshotApp:
    def __init__(self):
        # 加载配置
        self.config = self.load_config()
        
        self.root = tk.Tk()
        self.root.withdraw()  # 隐藏主窗口
        self.screenshot_window = None
        self.is_dragging = False
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.tray_icon = None  # 系统托盘图标
        
        # 注册截图快捷键
        keyboard.add_hotkey(self.config['screenshot_hotkey'], self.take_screenshot)
        
        print(f"截图工具已启动，按 '{self.config['screenshot_hotkey']}' 开始截图")
        print(f"按 '{self.config['exit_hotkey']}' 退出程序")
    
    def load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # 如果配置文件不存在，创建默认配置
            default_config = {
                "screenshot_hotkey": "ctrl+shift+s",
                "exit_hotkey": "esc",
                "window_transparency": 1.0,
                "always_on_top": True
            }
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, ensure_ascii=False, indent=2)
            return default_config
        
    def take_screenshot(self):
        """执行截图操作"""
        # 隐藏主窗口，确保截图时不会包含窗口
        self.root.withdraw()
        
        # 延迟一下确保窗口隐藏
        time.sleep(0.1)
        
        # 创建截图选择窗口
        self.selection_window = tk.Toplevel(self.root)
        self.selection_window.attributes('-alpha', 0.3)  # 半透明
        self.selection_window.overrideredirect(True)
        self.selection_window.attributes('-topmost', True)
        
        # 设置全屏大小
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.selection_window.geometry(f"{screen_width}x{screen_height}+0+0")
        
        # 创建画布用于选择区域
        self.canvas = tk.Canvas(self.selection_window, cursor="cross", bg="white", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # 绑定鼠标事件
        self.canvas.bind("<Button-1>", self.on_start)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        
        # 存储初始位置
        self.start_x = None
        self.start_y = None
        self.rect = None
        
        # 显示选择窗口
        self.selection_window.deiconify()
        
    def on_start(self, event):
        self.start_x = event.x
        self.start_y = event.y
        
        # 如果已经存在矩形，则删除它
        if self.rect:
            self.canvas.delete(self.rect)
        
    def on_drag(self, event):
        # 检查起始点是否有效
        if self.start_x is None or self.start_y is None:
            return
        
        # 如果已经存在矩形，则删除它
        if self.rect:
            self.canvas.delete(self.rect)
        
        # 计算矩形坐标
        x1, y1 = self.start_x, self.start_y
        x2, y2 = event.x, event.y
        
        # 创建新的矩形
        self.rect = self.canvas.create_rectangle(x1, y1, x2, y2, outline="red", width=2)
        
    def on_release(self, event):
        # 检查起始点是否有效
        if self.start_x is None or self.start_y is None:
            # 如果没有有效的起始点，直接关闭选择窗口
            if self.selection_window:
                self.selection_window.destroy()
                self.selection_window = None
            # 重新显示主窗口
            self.root.deiconify()
            return
        
        # 获取选择区域的坐标
        x1, y1 = self.start_x, self.start_y
        x2, y2 = event.x, event.y
        
        # 确保坐标顺序正确
        left = min(x1, x2)
        top = min(y1, y2)
        right = max(x1, x2)
        bottom = max(y1, y2)
        
        # 检查是否选择了有效区域
        if left == right or top == bottom:
            # 如果没有选择有效区域，直接关闭选择窗口
            if self.selection_window:
                self.selection_window.destroy()
                self.selection_window = None
            # 重新显示主窗口
            self.root.deiconify()
            return
        
        # 限制坐标在屏幕范围内
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        left = max(0, left)
        top = max(0, top)
        right = min(screen_width, right)
        bottom = min(screen_height, bottom)
        
        # 隐藏选择窗口
        if self.selection_window:
            self.selection_window.withdraw()
        
        # 执行框选截图
        with mss.mss() as sct:
            monitor = {"top": top, "left": left, "width": right - left, "height": bottom - top}
            screenshot = sct.grab(monitor)
            img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
            
        # 显示截图窗口，使用原始坐标位置
        self.show_screenshot_window(img, left, top)
        
        # 销毁选择窗口
        if self.selection_window:
            self.selection_window.destroy()
            self.selection_window = None
        
    def show_screenshot_window(self, img, x, y):
        """显示截图窗口"""
        if self.screenshot_window:
            self.screenshot_window.destroy()
        
        self.screenshot_window = tk.Toplevel(self.root)
        self.screenshot_window.title("截图")
        self.screenshot_window.overrideredirect(True)  # 无边框窗口
        
        # 根据配置设置置顶
        if self.config.get('always_on_top', True):
            self.screenshot_window.attributes('-topmost', True)  # 置顶
        
        # 根据配置设置透明度
        transparency = self.config.get('window_transparency', 1.0)
        if transparency < 1.0:
            self.screenshot_window.attributes('-alpha', transparency)
        
        # 将PIL图像转换为Tkinter可用的格式
        photo = ImageTk.PhotoImage(img)
        
        # 创建标签显示图像
        label = tk.Label(self.screenshot_window, image=photo, bg='white', bd=2, relief='solid')
        self.photo = photo  # 保持引用防止被垃圾回收
        label.pack()
        
        # 设置窗口大小
        self.screenshot_window.geometry(f"{img.width}x{img.height}+{x}+{y}")
        
        # 绑定鼠标事件以支持拖拽
        label.bind("<Button-1>", self.start_drag)
        label.bind("<B1-Motion>", self.drag_window)
        label.bind("<ButtonRelease-1>", self.stop_drag)
        
        # 绑定ESC键关闭窗口
        self.screenshot_window.bind("<Escape>", self.close_screenshot_window)
        
        # 设置窗口焦点
        self.screenshot_window.focus_set()
        
    def start_drag(self, event):
        """开始拖拽"""
        self.is_dragging = True
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        
    def drag_window(self, event):
        """拖拽窗口"""
        if self.is_dragging and self.screenshot_window:
            x = self.screenshot_window.winfo_x() + (event.x - self.drag_start_x)
            y = self.screenshot_window.winfo_y() + (event.y - self.drag_start_y)
            self.screenshot_window.geometry(f"+{x}+{y}")
            
    def stop_drag(self, event):
        """停止拖拽"""
        self.is_dragging = False
        
    def close_screenshot_window(self, event=None):
        """关闭截图窗口"""
        if self.screenshot_window:
            self.screenshot_window.destroy()
            self.screenshot_window = None
        
    def run(self):
        """运行应用程序"""
        # 监听退出快捷键 - 现在只隐藏主窗口而不是退出
        keyboard.add_hotkey(self.config['exit_hotkey'], self.hide_main_window)
        
        # 创建系统托盘图标
        self.create_tray_icon()
        
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.exit_app()
    
    def hide_main_window(self):
        """隐藏主窗口但不退出程序"""
        self.root.withdraw()
            
    def exit_app(self):
        """退出应用程序"""
        print("退出截图工具")
        # 销毁截图窗口
        if self.screenshot_window:
            try:
                self.screenshot_window.destroy()
            except tk.TclError:
                pass  # 窗口可能已经销毁
        # 停止键盘监听
        try:
            keyboard.unhook_all()
        except:
            pass
        # 退出托盘图标
        if hasattr(self, 'tray_icon') and self.tray_icon:
            try:
                self.tray_icon.stop()
            except:
                pass
        # 退出主窗口
        try:
            self.root.quit()
        except tk.TclError:
            pass
    
    def create_tray_icon(self):
        """创建系统托盘图标"""
        # 创建一个更美观的托盘图标
        icon_image = self.create_custom_icon()
        
        # 创建托盘图标
        self.tray_icon = pystray.Icon(
            name="Screenshot Tool",
            icon=icon_image,
            title="截图工具",
            menu=pystray.Menu(
                item('截图 (Ctrl+Shift+S)', self.take_screenshot),
                item('退出', self.tray_exit),
            )
        )
        
        # 在单独的线程中运行托盘图标
        threading.Thread(target=self.tray_icon.run, daemon=True).start()
    
    def create_custom_icon(self):
        """创建自定义图标"""
        # 创建一个64x64的图像
        img = Image.new('RGB', (64, 64))
        
        # 简单绘制一个截图相关的图案
        from PIL import ImageDraw
        draw = ImageDraw.Draw(img)
        
        # 填充背景色
        draw.rectangle([0, 0, 64, 64], fill=(70, 130, 180))  # 钢蓝色背景
        
        # 绘制一个矩形表示截图区域
        draw.rectangle([15, 15, 49, 49], outline=(255, 255, 255), width=3)
        
        # 绘制对角线表示截图动作
        draw.line([15, 15, 49, 49], fill=(255, 255, 255), width=2)
        
        # 返回创建的图像
        return img
    
    def tray_exit(self, icon, item):
        """从托盘退出"""
        # 使用after方法在主线程中安全退出
        self.root.after(100, self.exit_app)

def main():
    app = ScreenshotApp()
    app.run()

if __name__ == "__main__":
    main()