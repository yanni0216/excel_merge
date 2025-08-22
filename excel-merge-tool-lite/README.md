# Excel文件合并工具

## 🎯 功能介绍
一个简单易用的Excel文件合并工具，可以将多个结构相同的Excel文件合并成一个文件，自动去重表头，保留所有数据。

## ✨ 特点
- 🚀 **简单易用**：支持命令行和交互模式
- 📊 **智能合并**：自动识别表头，合并所有数据行
- 🛡️ **错误处理**：自动跳过空文件，显示详细进度
- 📈 **统计信息**：显示合并结果和数据统计
- 🔧 **灵活配置**：支持自定义输入目录、输出文件名和文件匹配模式

## 📋 系统要求
- Python 3.6 或更高版本
- pandas >= 1.3.0
- openpyxl >= 3.0.0

## 🚀 快速开始

### 方法一：自动安装（推荐）
1. 下载并解压工具包
2. 双击运行 `install.bat`（Windows）或 `install.sh`（Mac/Linux）
3. 按提示完成安装

### 方法二：手动安装
1. 确保已安装Python 3.6+
2. 安装依赖包：
   ```bash
   pip install -r requirements.txt
   ```

## 📖 使用方法

### 命令行模式（推荐）
```bash
# 合并当前目录下所有Excel文件
python merge_excel.py

# 指定输入目录和输出文件
python merge_excel.py -d /path/to/excel/files -o merged_result.xlsx

# 指定文件匹配模式
python merge_excel.py -d data -o result.xlsx -p "*.xlsx"
```

### 交互模式
直接运行程序，按提示输入参数：
```bash
python merge_excel.py
```

### 参数说明
- `-d, --directory`：Excel文件所在目录（默认：当前目录）
- `-o, --output`：输出文件名（默认：merged.xlsx）
- `-p, --pattern`：文件匹配模式（默认：*.xlsx）

## 📊 使用示例

### 示例1：合并关键词数据
```bash
python merge_excel.py -d keyword_data -o all_keywords.xlsx
```

### 示例2：合并销售数据
```bash
python merge_excel.py -d sales_reports -o monthly_sales.xlsx -p "*sales*.xlsx"
```

## 🔧 注意事项
1. **文件格式**：确保所有Excel文件具有相同的列结构
2. **文件名**：输出文件名不要与输入文件同名，避免覆盖
3. **数据完整性**：程序会自动跳过空文件，但会保留所有有效数据
4. **内存使用**：处理大量文件时请确保有足够内存

## 🐛 常见问题

### Q: 提示"ModuleNotFoundError: No module named 'pandas'"
A: 请先安装依赖包：`pip install -r requirements.txt`

### Q: 合并后数据不完整
A: 检查所有Excel文件是否具有相同的列名和结构

### Q: 程序运行很慢
A: 这是正常现象，处理大量文件需要时间，请耐心等待

## 📄 更新日志
- **v1.1**（2024-08-21）
  - 修复了只有1行数据的文件被错误跳过的问题
  - 改进了表头处理逻辑
  - 增强了错误处理机制
- **v1.0**（2024-08-21）
  - 初始版本发布

## 🤝 技术支持
如遇到问题，请检查：
1. Python版本是否符合要求
2. 依赖包是否正确安装
3. Excel文件格式是否一致
4. 文件路径是否正确

## 📜 许可证
本工具免费使用，请保留版权信息。

---
**Excel合并工具** - 让数据整理变得简单高效！