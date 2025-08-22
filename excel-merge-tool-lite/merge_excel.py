#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel文件合并工具
将多个字段相同的Excel文件合并成一个，只保留一行字段名
"""

import pandas as pd
import os
import glob
import sys
from pathlib import Path

def merge_excel_files(input_dir=".", output_file="merged.xlsx", file_pattern="*.xlsx"):
    """
    合并指定目录下的所有Excel文件
    
    参数:
        input_dir: 输入目录路径，默认为当前目录
        output_file: 输出文件名，默认为merged.xlsx
        file_pattern: 文件匹配模式，默认为*.xlsx
    """
    
    # 查找所有Excel文件
    excel_files = glob.glob(os.path.join(input_dir, file_pattern))
    
    if not excel_files:
        print(f"在目录 {input_dir} 中未找到匹配的Excel文件")
        return False
    
    print(f"找到 {len(excel_files)} 个Excel文件:")
    for file in excel_files:
        print(f"  - {os.path.basename(file)}")
    
    all_data = []
    
    # 读取所有Excel文件
    for file in excel_files:
        try:
            # 读取Excel文件，默认读取第一个工作表
            df = pd.read_excel(file)
            
            # 检查文件是否为空
            if df.empty or len(df) == 0:
                print(f"警告: {file} 是空文件，跳过")
                continue
            
            # 所有行都是数据行（因为pandas已经把列名作为header了）
            data_rows = df
            all_data.append(data_rows)
            
            print(f"已读取: {os.path.basename(file)} - {len(data_rows)} 行数据")
            
        except Exception as e:
            print(f"错误: 读取 {file} 时出错: {e}")
            continue
    
    if not all_data:
        print("没有找到可合并的数据")
        return False
    
    # 读取第一个文件获取表头
    try:
        first_file = pd.read_excel(excel_files[0])
        header = first_file.columns  # 使用列名作为表头
    except Exception as e:
        print(f"错误: 读取表头时出错: {e}")
        return False
    
    # 合并所有数据
    merged_data = pd.concat(all_data, ignore_index=True)
    
    # 设置正确的列名
    merged_data.columns = header
    
    # 保存合并后的文件
    try:
        merged_data.to_excel(output_file, index=False)
        print(f"\n合并完成！共 {len(merged_data)} 行数据")
        print(f"输出文件: {output_file}")
        return True
    except Exception as e:
        print(f"错误: 保存文件时出错: {e}")
        return False

def main():
    """主函数"""
    print("=== Excel文件合并工具 ===")
    print("将多个字段相同的Excel文件合并成一个，只保留一行字段名")
    print()
    
    # 获取用户输入
    input_dir = input("请输入Excel文件所在目录（默认为当前目录）: ").strip()
    if not input_dir:
        input_dir = "."
    
    output_file = input("请输入输出文件名（默认为merged.xlsx）: ").strip()
    if not output_file:
        output_file = "merged.xlsx"
    
    file_pattern = input("请输入文件匹配模式（默认为*.xlsx）: ").strip()
    if not file_pattern:
        file_pattern = "*.xlsx"
    
    # 检查目录是否存在
    if not os.path.exists(input_dir):
        print(f"错误: 目录 {input_dir} 不存在")
        return
    
    # 执行合并
    success = merge_excel_files(input_dir, output_file, file_pattern)
    
    if success:
        print("\n合并成功！")
    else:
        print("\n合并失败！")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # 命令行模式
        import argparse
        parser = argparse.ArgumentParser(description="合并多个Excel文件")
        parser.add_argument("-d", "--directory", default=".", 
                          help="Excel文件所在目录，默认为当前目录")
        parser.add_argument("-o", "--output", default="merged.xlsx",
                          help="输出文件名，默认为merged.xlsx")
        parser.add_argument("-p", "--pattern", default="*.xlsx",
                          help="文件匹配模式，默认为*.xlsx")
        
        args = parser.parse_args()
        merge_excel_files(args.directory, args.output, args.pattern)
    else:
        # 交互模式
        main()