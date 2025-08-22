# 📦 Excel合并工具 - 分发指南

## 🎯 分发方式选择

### 方式一：源码分发（推荐 - 最简单）
**适用对象**：有基本Python环境的用户

**分发内容**：
```
excelmerge/
├── merge_excel.py      # 核心程序
├── run.py             # 一键运行版本  
├── requirements.txt   # 依赖列表
├── install.sh         # Mac/Linux安装脚本
├── install.bat        # Windows安装脚本
├── start.sh           # Mac/Linux启动脚本
├── start.bat          # Windows启动脚本
├── README.md          # 详细说明文档
├── 使用说明.txt        # 中文简要说明
└── data/              # 示例数据（可选）
```

**用户使用步骤**：
1. 解压文件包
2. 双击运行 `install.bat`（Windows）或 `install.sh`（Mac/Linux）
3. 双击运行 `start.bat`（Windows）或 `start.sh`（Mac/Linux）

### 方式二：PyInstaller打包（零依赖）
**适用对象**：完全不懂编程的用户

**特点**：
- 单个可执行文件
- 无需安装Python
- 文件较大（~50MB）

### 方式三：PyPI发布（专业用户）
**适用对象**：Python开发者

**安装命令**：
```bash
pip install excel-merge-tool
```

## 🚀 当前状态
- ✅ 源码分发包已准备完毕
- ✅ 安装脚本已创建
- ✅ 一键启动脚本已创建
- ✅ 详细文档已完成
- ⏳ 可根据需要创建PyInstaller版本

## 📋 推荐分发方式
**源码分发** - 最平衡的方案，兼顾易用性和文件大小