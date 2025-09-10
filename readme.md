# SJTU Office Automation Scripts

本项目收录我在SJTU行政办公室搬砖期间为提升效率编写的脚本。所有脚本均为通用型办公工具，不涉及任何具体业务逻辑或敏感数据，仅作记录与分享。

🔧 **功能涵盖**：PDF 批量处理、图像转换、OCR 文字提取、浏览器自动化等常见场景。  
🎯 **适合人群**：希望用代码减少重复劳动的同学 / 行政人员 / 初级开发者。

---

## 📦 获取代码

### 方法一：下载 ZIP（推荐给初学者）
1. 访问 [GitHub 项目地址](https://github.com/EthanCu1/SJTU-Office-Automation)
2. 点击绿色的 **"Code" → "Download ZIP"**
3. 解压到本地任意目录

### 方法二：使用 Git 克隆
```bash
git clone https://github.com/EthanCu1/SJTU-Office-Automation.git
cd SJTU-Office-Automation
```

## ⚙️ 环境配置

### 推荐方式：使用 Conda 创建独立环境

1. 安装 Anaconda 或 Miniconda

   下载 [Anaconda](https://www.anaconda.com/products/distribution)或[Miniconda](https://docs.conda.io/en/latest/miniconda.html)并安装

2. 创建并激活环境
   打开 Anaconda Prompt，运行：
   ```bash
    # 进入项目根目录（即包含environment.yml文件的目录）
    # Windows示例：cd C:\Users\YourName\Downloads\SJTU-Office-Automation
    # macOS/Linux示例：cd /Users/YourName/Downloads/SJTU-Office-Automation

    # 创建环境
    conda env create -f environment.yml

    # 激活环境
    conda activate office-automation
    ```
### 额外依赖

| 工具 | 用途 | 安装说明 |
|------|------|----------|
| Poppler | PDF 转图像必需 | 下载 [Poppler for Windows](http://blog.alivate.com.au/poppler-windows/)，解压后将 bin 目录添加到系统 PATH |
| Chrome 浏览器 | 浏览器自动化 | 下载安装 [Google Chrome](https://www.google.com/chrome/) |

## 📁 脚本功能介绍

### 📄 PDF 处理 (pdf/)

| 脚本 | 功能 |
|------|------|
| [pdf_merger.py](pdf/pdf_merger.py) | 合并多个 PDF 文件 |
| [pdf_splitter.py](pdf/pdf_splitter.py) | 按页数拆分 PDF |
| [pdf_to_image_converter.py](pdf/pdf_to_image_converter.py) | PDF 转 JPG/PNG 图片 |
| [pdf_page_counter.py](pdf/pdf_page_counter.py) | 统计目录下所有 PDF 总页数 |
| [pdf_cleaner.py](pdf/pdf_cleaner.py) | 删除第一层 PDF 文件（非递归） |
| [pdf_watermark_remover.py](pdf/pdf_watermark_remover.py) | 尝试去除水印（基于图像处理） |

### 🖼️ 图像处理 (picture/)

| 脚本 | 功能 |
|------|------|
| [image_to_pdf_converter.py](picture/image_to_pdf_converter.py) | JPG 图片转 PDF |
| [image_counter.py](picture/image_counter.py) | 递归统计 JPG/JPEG 文件数量 |
| [ocr_text_extractor.py](picture/ocr_text_extractor.py) | 使用 OCR 提取图片中的中文文本 |

### 🌐 浏览器自动化 (explorer/)

| 脚本 | 功能 |
|------|------|
| [browser_automation_controller.py](explorer/browser_automation_controlle.py) | 控制 Chrome 自动打开/切换/关闭标签页 |

## ▶️ 如何运行

1. 激活环境：
   ```bash
   conda activate office-automation
   ```

2. 进入脚本目录并运行（以合并 PDF 为例）：
   ```bash
   cd pdf
   python pdf_merger.py
   ```

3. 修改参数：大多数脚本在 `if __name__ == "__main__":` 中提供可调参数（如输入路径），请根据需要修改。

## ⚠️ 注意事项

1. 首次运行 OCR 脚本会自动下载模型，请保持网络畅通。
2. PDF 转图像需 Poppler 支持，否则会报错。
3. 浏览器自动化需已安装 Chrome。
4. 部分脚本会删除或修改原文件，建议先备份重要数据。
5. 若遇权限问题，尝试以管理员身份运行终端。

## 🛑 免责声明

⚠️ 本项目为个人学习与效率实践记录，非上海交通大学官方项目。

🔒 所有代码均已脱敏，不包含任何真实业务数据或内部流程。

