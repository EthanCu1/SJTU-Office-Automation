import os
import tempfile
from pdf2image import convert_from_path
from PIL import Image
from PyPDF2 import PdfMerger

def remove_watermark_by_image_processing(
    input_pdf, 
    output_pdf, 
    dpi=300, 
    threshold=200, 
    poppler_path=None
):
    """
    通过PDF转图片后二值化处理去除灰色水印
    
    参数:
        input_pdf (str): 输入带水印的PDF路径
        output_pdf (str): 输出去水印后的PDF路径
        dpi (int): 转换图片时的分辨率，建议300以上保证清晰度
        threshold (int): 二值化阈值(0-255)，高于此值的像素变为白色，应高于水印灰度
        poppler_path (str, optional): poppler的路径
    """
    # 验证参数
    if not os.path.exists(input_pdf):
        print(f"错误：输入文件不存在 - {input_pdf}")
        return
        
    if not (0 <= threshold <= 255):
        print(f"错误：阈值必须在0-255之间，当前值：{threshold}")
        return
    
    # 创建临时目录存放处理后的图片
    with tempfile.TemporaryDirectory() as temp_dir:
        try:
            # 1. 将PDF转换为图片
            print(f"正在将PDF转换为图片 (DPI: {dpi})...")
            images = convert_from_path(
                input_pdf,
                dpi=dpi,
                poppler_path=poppler_path,
                fmt='png'  # 使用PNG保持高质量
            )
            
            # 2. 对每张图片进行二值化处理
            processed_images = []
            for i, img in enumerate(images):
                # 转换为灰度图
                gray_img = img.convert('L')
                
                # 二值化处理：高于阈值的变为白色(255)，否则为黑色(0)
                processed_img = gray_img.point(lambda x: 255 if x >= threshold else 0, '1')
                
                # 保存处理后的图片
                img_path = os.path.join(temp_dir, f"page_{i+1}.png")
                processed_img.save(img_path)
                processed_images.append(img_path)
                print(f"已处理第 {i+1} 页")
            
            # 3. 将处理后的图片合并为PDF
            print("正在将图片合并为PDF...")
            merger = PdfMerger()
            for img_path in processed_images:
                # 将图片转换为PDF并添加到合并器
                img = Image.open(img_path)
                pdf_bytes = tempfile.BytesIO()
                img.save(pdf_bytes, format='PDF')
                pdf_bytes.seek(0)
                merger.append(pdf_bytes)
            
            # 保存最终PDF
            with open(output_pdf, 'wb') as f:
                merger.write(f)
            
            print(f"去水印完成，已保存至：{output_pdf}")
            
        except Exception as e:
            print(f"处理失败：{str(e)}")
        finally:
            if 'merger' in locals():
                merger.close()

# 使用示例
if __name__ == "__main__":
    # 配置参数
    INPUT_PDF = "watermarked.pdf"       # 带水印的PDF
    OUTPUT_PDF = "no_watermark.pdf"     # 去水印后的PDF
    DPI = 300                           # 分辨率，建议300-600
    THRESHOLD = 200                     # 二值化阈值，根据水印灰度调整
    POPPLER_PATH = r"E:\poppler-24.08.0\Library\bin"  # 替换为你的poppler路径
    
    # 调用去水印函数
    remove_watermark_by_image_processing(
        INPUT_PDF, 
        OUTPUT_PDF, 
        dpi=DPI, 
        threshold=THRESHOLD, 
        poppler_path=POPPLER_PATH
    )
