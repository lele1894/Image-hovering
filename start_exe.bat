@echo off
chcp 65001 >nul
echo 启动截图工具...
echo 请确保首次运行以管理员身份运行（如果需要截图权限）
echo 注意：需要系统已安装Python依赖
start "" "dist\截图工具.exe"
pause