@echo off
chcp 65001 >nul
echo 正在打包截图工具...
echo 使用onefile模式，生成单个exe文件，使用ico.png图标
pyinstaller --onefile --windowed --name=截图工具 --icon=ico.png --exclude-module matplotlib --exclude-module numpy --exclude-module scipy --exclude-module pandas --exclude-module PyQt5 --exclude-module PyQt6 --exclude-module PySide2 --exclude-module PySide6 run.py
echo 打包完成！
echo 生成单个exe文件：dist\截图工具.exe
pause