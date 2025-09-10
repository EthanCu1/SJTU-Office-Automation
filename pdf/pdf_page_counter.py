import os
from PyPDF2 import PdfReader

def count_pdf_pages(root_dir):
    """
    统计根目录下所有PDF文件的总页数
    :param root_dir: 根目录路径
    :return: 总页数，以及包含各PDF文件路径和页数的字典
    """
    total_pages = 0
    pdf_info = {}
    
    # 遍历根目录及其子目录
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            # 检查文件是否为PDF
            if filename.lower().endswith('.pdf'):
                pdf_path = os.path.join(dirpath, filename)
                try:
                    # 打开PDF文件并获取页数
                    with open(pdf_path, 'rb') as f:
                        reader = PdfReader(f)
                        num_pages = len(reader.pages)
                        total_pages += num_pages
                        pdf_info[pdf_path] = num_pages
                        print(f"已处理: {pdf_path} - {num_pages}页")
                except Exception as e:
                    print(f"处理文件 {pdf_path} 时出错: {str(e)}")
    
    return total_pages, pdf_info

if __name__ == "__main__":

    root_directory = "result_test"
    
    print(f"开始统计目录 {root_directory} 下所有PDF文件的页数...\n")
    total, pdfs = count_pdf_pages(root_directory)
    
    print("\n统计结果:")
    print(f"总PDF文件数: {len(pdfs)}个")
    print(f"总页数: {total}页")
    