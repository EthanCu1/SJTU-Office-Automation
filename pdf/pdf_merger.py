import os
import re
from PyPDF2 import PdfMerger

def natural_sort_key(s):
    """用于自然排序的辅助函数，提取字符串中的数字进行排序"""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('(\d+)', s)]

def merge_pdfs(input_dir, output_path, order=None, sort_mode='name'):
    """
    合并文件夹中的PDF文件
    
    参数:
        input_dir (str): 包含PDF文件的文件夹路径
        output_path (str): 合并后PDF的保存路径
        order (list, optional): 按指定文件名列表顺序合并，列表元素为文件名（含.pdf）
        sort_mode (str, optional): 排序模式，当order为None时生效
            'name' - 按文件名默认排序
            'natural' - 按文件名中的自然数递增排序
    """
    # 获取文件夹中所有PDF文件
    all_pdfs = [f for f in os.listdir(input_dir) if f.lower().endswith('.pdf')]
    
    if not all_pdfs:
        print("错误：指定文件夹中没有找到PDF文件")
        return
    
    # 确定合并顺序
    merge_order = []
    if order is not None and isinstance(order, list) and order:
        # 仅处理order列表中存在的PDF文件
        merge_order = [f for f in order if f in all_pdfs]
        # 提示未找到的文件
        missing = [f for f in order if f not in all_pdfs]
        if missing:
            print(f"警告：以下文件不存在或不是PDF，已跳过：{', '.join(missing)}")
    else:
        # 按指定模式排序
        if sort_mode == 'natural':
            merge_order = sorted(all_pdfs, key=natural_sort_key)
        else:  # 默认按文件名排序
            merge_order = sorted(all_pdfs)
    
    if not merge_order:
        print("错误：没有可合并的PDF文件")
        return
    
    # 执行合并
    merger = PdfMerger()
    try:
        for pdf_file in merge_order:
            pdf_path = os.path.join(input_dir, pdf_file)
            merger.append(pdf_path)
            print(f"已添加：{pdf_file}")
        
        # 保存合并后的文件
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        merger.write(output_path)
        print(f"\nPDF合并完成，已保存至：{output_path}")
        
        # 打印最终合并顺序
        print("\n此次合并的文件顺序：")
        for i, pdf_file in enumerate(merge_order, 1):
            print(f"{i}. {pdf_file}")
            
    except Exception as e:
        print(f"合并失败：{str(e)}")
    finally:
        merger.close()

# 使用示例
if __name__ == "__main__":
    # 配置参数
    INPUT_DIRECTORY = "pdfs_to_merge"  # 存放PDF的文件夹
    OUTPUT_FILE = "merged_result.pdf"  # 合并后的文件名
    
    # 示例1：按自然排序（识别文件名中的数字）
    # merge_pdfs(INPUT_DIRECTORY, OUTPUT_FILE, sort_mode='natural')
    
    # 示例2：按指定顺序合并
    # custom_order = ["file2.pdf", "file1.pdf", "file3.pdf"]
    # merge_pdfs(INPUT_DIRECTORY, OUTPUT_FILE, order=custom_order)
    
    # 示例3：按默认文件名排序
    merge_pdfs(INPUT_DIRECTORY, OUTPUT_FILE)
    