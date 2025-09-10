import os

def delete_top_level_pdfs(target_folder, dry_run=False):
    """
    仅删除目标文件夹「第一层」的所有PDF文件（不遍历子文件夹）
    
    参数:
        target_folder (str): 要处理的目标文件夹路径
        dry_run (bool): 测试模式，True时仅预览待删除文件，不实际删除
    """
    # 验证目标路径有效性
    if not os.path.exists(target_folder):
        print(f"错误：目标文件夹不存在 → {target_folder}")
        return
    if not os.path.isdir(target_folder):
        print(f"错误：{target_folder} 不是合法文件夹（是文件路径）")
        return

    deleted_count = 0
    # 仅处理文件夹第一层的内容（不递归）
    for item_name in os.listdir(target_folder):
        # 拼接完整路径
        item_path = os.path.join(target_folder, item_name)
        
        # 只删除「文件」且「后缀为PDF」的内容（跳过子文件夹）
        if os.path.isfile(item_path) and item_name.lower().endswith('.pdf'):
            if dry_run:
                print(f"[测试模式] 待删除：{item_path}")
            else:
                try:
                    os.remove(item_path)
                    print(f"已删除：{item_path}")
                    deleted_count += 1
                except Exception as e:
                    print(f"删除失败 → {item_path}：{str(e)}")  # 捕获权限不足等异常

    # 输出结果统计
    if dry_run:
        print(f"\n✅ 测试完成：共发现 {deleted_count} 个第一层PDF文件待删除")
    else:
        print(f"\n✅ 操作完成：共删除 {deleted_count} 个第一层PDF文件")

if __name__ == "__main__":
    # 配置目标文件夹（请替换为你的实际路径）
    TARGET_FOLDER = r"E:\Your\Target\Folder"  # Windows示例
    
    # 先执行测试模式确认要删除的文件
    # delete_top_level_pdfs(TARGET_FOLDER, dry_run=True)
    
    # 确认无误后执行实际删除（取消下面一行的注释）
    # delete_top_level_pdfs(TARGET_FOLDER)
    