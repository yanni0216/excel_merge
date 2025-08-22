@echo off
chcp 65001 > nul
REM Excel合并工具安装脚本 (Windows)

echo ==========================================
echo     Excel文件合并工具 - 自动安装程序
echo ==========================================
echo.

REM 检查Python是否安装
python --version > nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到Python
    echo 请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ 检测到%PYTHON_VERSION%
echo.

REM 检查pip是否可用
pip --version > nul 2>&1
if errorlevel 1 (
    echo ❌ 错误: 未找到pip
    echo 请确保pip已正确安装
    pause
    exit /b 1
)

echo 📦 正在安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ 依赖包安装失败
    echo 请检查网络连接或手动运行: pip install -r requirements.txt
    pause
    exit /b 1
) else (
    echo ✅ 依赖包安装成功
)

echo.
echo 🧪 测试工具是否正常工作...
python merge_excel.py --help > nul 2>&1
if errorlevel 1 (
    echo ⚠️  工具测试未通过，但可能仍可正常使用
) else (
    echo ✅ 工具测试通过
)

echo.
echo 🎉 安装完成！
echo.
echo 📖 使用方法：
echo   命令行模式: python merge_excel.py -d 输入目录 -o 输出文件.xlsx
echo   交互模式:   python merge_excel.py
echo.
echo 📚 详细说明请查看 README.md 文件
echo ==========================================
pause