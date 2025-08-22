#!/bin/bash
# Excel合并工具安装脚本 (Mac/Linux)

echo "=========================================="
echo "    Excel文件合并工具 - 自动安装程序"
echo "=========================================="
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到Python 3"
    echo "请先安装Python 3.6或更高版本"
    echo "下载地址: https://www.python.org/downloads/"
    exit 1
fi

echo "✅ 检测到Python版本: $(python3 --version)"
echo ""

# 检查pip是否可用
if ! command -v pip3 &> /dev/null; then
    echo "❌ 错误: 未找到pip3"
    echo "请确保pip已正确安装"
    exit 1
fi

echo "📦 正在安装依赖包..."
if pip3 install -r requirements.txt; then
    echo "✅ 依赖包安装成功"
else
    echo "❌ 依赖包安装失败"
    echo "请检查网络连接或手动运行: pip3 install -r requirements.txt"
    exit 1
fi

echo ""
echo "🧪 测试工具是否正常工作..."
if python3 merge_excel.py --help &> /dev/null; then
    echo "✅ 工具测试通过"
else
    echo "⚠️  工具测试未通过，但可能仍可正常使用"
fi

echo ""
echo "🎉 安装完成！"
echo ""
echo "📖 使用方法："
echo "  命令行模式: python3 merge_excel.py -d 输入目录 -o 输出文件.xlsx"
echo "  交互模式:   python3 merge_excel.py"
echo ""
echo "📚 详细说明请查看 README.md 文件"
echo "=========================================="