import os
from pdf2image import convert_from_path

def pdf_to_images(pdf_path, output_dir, fmt='jpg', dpi=200, poppler_path=None):
    """将PDF文件转换为图片"""
    # 强制格式为小写并验证
    fmt = fmt.lower()
    supported_formats = {'jpg', 'jpeg', 'png'}
    if fmt not in supported_formats:
        print(f"错误：不支持的格式 {fmt}，仅支持 {supported_formats}")
        return
        
    # 处理JPG的特殊情况（PIL接受'JPEG'格式标识）
    save_format = 'JPEG' if fmt in ['jpg', 'jpeg'] else fmt.upper()
    
    os.makedirs(output_dir, exist_ok=True)
    pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
    
    try:
        images = convert_from_path(
            pdf_path, 
            dpi=dpi,
            poppler_path=poppler_path
        )
        
        for i, image in enumerate(images):
            output_path = os.path.join(output_dir, f"{pdf_name}_page_{i+1}.{fmt}")
            # 使用PIL支持的格式标识保存
            image.save(output_path, save_format)
            print(f"已保存: {output_path}")
            
    except Exception as e:
        print(f"转换失败: {str(e)}")

def batch_convert_pdfs(input_dir, output_dir, fmt='jpg', dpi=200, poppler_path=None):
    """批量转换目录中的所有PDF文件"""
    for filename in os.listdir(input_dir):
        if filename.lower().endswith('.pdf'):
            pdf_path = os.path.join(input_dir, filename)
            print(f"正在处理: {pdf_path}")
            pdf_to_images(pdf_path, output_dir, fmt, dpi, poppler_path)


if __name__ == "__main__":
    # 配置参数
    INPUT_DIR = "src_pdf"    
    OUTPUT_DIR = "src_jpg"  
    IMAGE_FORMAT = "jpg"  # 这里可以是jpg、jpeg或png
    DPI = 150                  
    # 请替换为你的poppler实际路径
    POPPLER_PATH = r"E:\poppler-24.08.0\Library\bin"  
    
    batch_convert_pdfs(INPUT_DIR, OUTPUT_DIR, IMAGE_FORMAT, DPI, POPPLER_PATH)
    print("转换完成!")
