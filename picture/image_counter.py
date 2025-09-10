import os

def count_jpg_files(directory):
    """
    递归统计指定目录下所有JPG/JPEG文件的总数
    
    参数:
        directory: 要统计的目录路径
    返回:
        目录下所有JPG/JPEG文件的数量
    """
    # 初始化计数器
    count = 0
    
    # 检查目录是否存在
    if not os.path.exists(directory):
        print(f"错误：目录 '{directory}' 不存在")
        return 0
    
    if not os.path.isdir(directory):
        print(f"错误：'{directory}' 不是一个有效的目录")
        return 0
    
    # 递归遍历目录
    for root, dirs, files in os.walk(directory):
        # 统计当前目录下的JPG文件
        for file in files:
            # 不区分大小写检查文件扩展名
            if file.lower().endswith(('.jpg', '.jpeg')):
                count += 1
                # 可选：打印找到的文件路径
                # print(os.path.join(root, file))
    
    return count

if __name__ == "__main__":
    # 指定要统计的目录（可以修改为实际目录路径）
    target_directory = "result"  # 默认当前目录
    
    # 调用函数统计JPG文件数量
    jpg_count = count_jpg_files(target_directory)
    
    # 输出结果
    print(f"在目录 '{os.path.abspath(target_directory)}' 及其子目录中")
    print(f"共找到 {jpg_count} 个 JPG/JPEG 文件")
