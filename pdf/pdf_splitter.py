import os
from PyPDF2 import PdfReader, PdfWriter

def split_pdf(input_path, output_dir, pages_per_file=1):
    """
    将PDF文件按指定页数拆分
    
    参数:
        input_path (str): 输入PDF文件路径
        output_dir (str): 输出目录
        pages_per_file (int): 每个拆分文件包含的页数，默认1页
    """
    # 验证输入
    if not os.path.exists(input_path):
        print(f"错误：输入文件不存在 - {input_path}")
        return
        
    if pages_per_file < 1:
        print(f"错误：每页文件页数必须大于0，当前值：{pages_per_file}")
        return
    
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 读取PDF
    try:
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        print(f"开始拆分PDF，共 {total_pages} 页，每 {pages_per_file} 页一个文件")
        
        # 计算拆分后的文件数量
        num_files = (total_pages + pages_per_file - 1) // pages_per_file
        
        # 拆分PDF
        for file_num in range(num_files):
            # 计算当前文件的起始页和结束页
            start_page = file_num * pages_per_file
            end_page = min(start_page + pages_per_file, total_pages)
            
            # 创建PDF写入器
            writer = PdfWriter()
            
            # 添加页面
            for page in range(start_page, end_page):
                writer.add_page(reader.pages[page])
            
            # 生成输出文件名
            input_filename = os.path.splitext(os.path.basename(input_path))[0]
            output_filename = f"{input_filename}_part_{file_num + 1}.pdf"
            output_path = os.path.join(output_dir, output_filename)
            
            # 保存拆分后的文件
            with open(output_path, "wb") as f:
                writer.write(f)
            
            print(f"已保存：{output_path}（第 {start_page + 1}-{end_page} 页）")
            
        print(f"拆分完成，共生成 {num_files} 个文件")
        
    except Exception as e:
        print(f"拆分失败：{str(e)}")

# 使用示例
if __name__ == "__main__":
    # 配置参数
    INPUT_PDF = "input.pdf"       # 输入PDF文件路径
    OUTPUT_DIRECTORY = "output"   # 输出目录
    PAGES_PER_FILE = 3            # 每个文件包含的页数
    
    # 调用拆分函数
    split_pdf(INPUT_PDF, OUTPUT_DIRECTORY, PAGES_PER_FILE)
