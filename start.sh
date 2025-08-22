#!/bin/bash
# Excel合并工具 - 一键启动脚本 (Mac/Linux)

clear
echo "🚀 启动Excel文件合并工具..."
echo ""

# 检查是否在正确目录
if [ ! -f "merge_excel.py" ]; then
    echo "❌ 错误: 请在工具目录下运行此脚本"
    echo "当前目录: $(pwd)"
    exit 1
fi

# 运行工具
python3 run.py