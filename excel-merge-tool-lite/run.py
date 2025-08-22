#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel文件合并工具 - 一键运行版本
直接运行此文件即可使用合并功能
"""

import os
import sys
import subprocess

def check_dependencies():
    """检查并安装依赖"""
    try:
        import pandas
        import openpyxl
        return True
    except ImportError:
        print("📦 检测到缺少依赖包，正在自动安装...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ 依赖安装成功！")
            return True
        except subprocess.CalledProcessError:
            print("❌ 依赖安装失败，请手动运行: pip install -r requirements.txt")
            return False

def main():
    """主函数"""
    print("🚀 Excel文件合并工具")
    print("=" * 40)
    
    # 检查依赖
    if not check_dependencies():
        input("按Enter键退出...")
        return
    
    # 导入合并模块
    try:
        from merge_excel import merge_excel_files
    except ImportError:
        print("❌ 错误: 找不到merge_excel.py文件")
        input("按Enter键退出...")
        return
    
    print("\n📁 请选择操作模式:")
    print("1. 快速模式 - 合并当前目录下所有Excel文件")
    print("2. 自定义模式 - 指定目录和输出文件")
    print("3. 退出")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == "1":
        # 快速模式
        print("\n🔄 正在合并当前目录下的Excel文件...")
        success = merge_excel_files(".", "merged_output.xlsx")
        if success:
            print("🎉 合并完成！输出文件: merged_output.xlsx")
        else:
            print("❌ 合并失败")
            
    elif choice == "2":
        # 自定义模式
        input_dir = input("\n📂 请输入Excel文件所在目录 (默认为当前目录): ").strip()
        if not input_dir:
            input_dir = "."
            
        output_file = input("📄 请输入输出文件名 (默认为merged.xlsx): ").strip()
        if not output_file:
            output_file = "merged.xlsx"
            
        print(f"\n🔄 正在合并 {input_dir} 目录下的Excel文件...")
        success = merge_excel_files(input_dir, output_file)
        if success:
            print(f"🎉 合并完成！输出文件: {output_file}")
        else:
            print("❌ 合并失败")
            
    elif choice == "3":
        print("👋 再见！")
        return
    else:
        print("❌ 无效选择")
    
    input("\n按Enter键退出...")

if __name__ == "__main__":
    main()