@echo off
chcp 65001 > nul
REM Excel合并工具 - 一键启动脚本 (Windows)

cls
echo 🚀 启动Excel文件合并工具...
echo.

REM 检查是否在正确目录
if not exist "merge_excel.py" (
    echo ❌ 错误: 请在工具目录下运行此脚本
    echo 当前目录: %CD%
    pause
    exit /b 1
)

REM 运行工具
python run.py
pause