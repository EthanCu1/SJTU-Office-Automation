import os
from PIL import Image

def convert_single_jpg_to_pdf_and_delete(folder_path):
    """
    将指定文件夹中的每个JPG图片转换为单独的PDF文件，并删除原始JPG图片
    """
    # 获取文件夹中所有JPG文件
    jpg_files = [f for f in os.listdir(folder_path) 
                if f.lower().endswith('.jpg') and os.path.isfile(os.path.join(folder_path, f))]
    
    if not jpg_files:
        print("文件夹中没有找到JPG图片")
        return
    
    for jpg_file in jpg_files:
        try:
            # 构建文件路径
            jpg_path = os.path.join(folder_path, jpg_file)
            # 生成PDF文件名（与JPG同名，仅扩展名不同）
            pdf_name = os.path.splitext(jpg_file)[0] + ".pdf"
            pdf_path = os.path.join(folder_path, pdf_name)
            
            # 打开图片
            img = Image.open(jpg_path)
            
            # 转换为RGB模式（处理可能的透明通道）
            if img.mode in ('RGBA', 'LA'):
                background = Image.new(img.mode[:-1], img.size, (255, 255, 255))
                background.paste(img, img.split()[-1])
                img = background
            elif img.mode == 'P':
                img = img.convert('RGB')
                
            # 保存为PDF
            img.save(pdf_path, "PDF")
            print(f"已生成PDF: {pdf_path}")
            
            # 关闭图片
            img.close()
            
            # 删除原始JPG文件
            os.remove(jpg_path)
            print(f"已删除: {jpg_path}")
                
        except Exception as e:
            print(f"处理 {jpg_file} 时出错: {str(e)}")

if __name__ == "__main__":
    # 替换为你的文件夹路径
    target_folder = 'E:\\ocr\\校企联聘 - 副本'
    convert_single_jpg_to_pdf_and_delete(target_folder)
    print("所有处理已完成")
    
