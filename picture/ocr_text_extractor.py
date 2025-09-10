import easyocr

def ocr_chinese_only(image_path):
    """
    使用 easyocr 识别图片中的文字，只保留中文汉字
    
    Args:
        image_path (str): 图片文件路径
    """
    # 创建 Reader，使用简体中文模型
    reader = easyocr.Reader(['ch_sim', 'en'], gpu=True)  # 如果没有 GPU，gpu=False
    
    # 识别
    result = reader.readtext(image_path, detail=0)  # 只返回文本
    
    # 合并所有行
    all_text = ''.join(result)
    
    return all_text