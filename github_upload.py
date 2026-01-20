
# 该脚本用于说明如何通过GitHub网页端上传文件夹
# GitHub网页端上传文件夹的步骤如下：

# 1. 登录GitHub并进入目标仓库
# 2. 点击"Add file"按钮
# 3. 选择"Upload files"选项
# 4. 拖拽或选择本地文件夹中的文件
# 5. 填写提交信息
# 6. 点击"Commit changes"完成上传

# 注意事项：
# - 网页端上传单文件大小限制为25MB
# - 大文件需使用Git命令行工具上传（最大100MB/文件）
# - 文件夹需先压缩为zip格式才能通过网页端上传
# - 上传后会自动创建文件夹结构

# 以下为使用Git命令行上传文件夹的示例代码
import os
import subprocess

def upload_folder_via_git(local_path, repo_url, commit_msg="Add folder"):
    """
    使用Git命令行上传文件夹到GitHub
    :param local_path: 本地文件夹路径
    :param repo_url: GitHub仓库URL
    :param commit_msg: 提交信息
    """
    # 进入文件夹目录
    os.chdir(local_path)
    
    # 初始化Git仓库
    subprocess.run(["git", "init"], check=True)
    
    # 添加所有文件
    subprocess.run(["git", "add", "."], check=True)
    
    # 提交文件
    subprocess.run(["git", "commit", "-m", commit_msg], check=True)
    
    # 添加远程仓库
    subprocess.run(["git", "remote", "add", "origin", repo_url], check=True)
    
    # 推送到GitHub
    subprocess.run(["git", "push", "-u", "origin", "main"], check=True)

if __name__ == "__main__":
    # 示例调用
    local_path = r"C:\Users\waju1001\Desktop\desk\py"  # 本地文件夹路径
    upload_folder_via_git(local_path, "https://github.com/MrJson13/py.git")
    # pass
