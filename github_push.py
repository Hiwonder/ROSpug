#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub Push Tool - 命令行交互式上传工具
"""

import os
import sys
import subprocess
import re
import shutil

# 颜色定义
class Colors:
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    DIM = '\033[2m'

def print_banner():
    """打印横幅"""
    print(f"""
{Colors.CYAN}{Colors.BOLD}╔═══════════════════════════════════════════════════════════╗
║         GitHub Push Tool - GitHub 上传工具                 ║
╚═══════════════════════════════════════════════════════════╝{Colors.RESET}
    """)

def print_section(title):
    """打印分区标题"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}▶ {title}{Colors.RESET}")
    print(Colors.DIM + "─" * 50 + Colors.RESET)

def print_success(msg):
    print(f"{Colors.GREEN}✓ {msg}{Colors.RESET}")

def print_error(msg):
    print(f"{Colors.RED}✗ {msg}{Colors.RESET}")

def print_warning(msg):
    print(f"{Colors.YELLOW}⚠ {msg}{Colors.RESET}")

def print_info(msg):
    print(f"  {msg}")

def run_cmd(cmd, cwd=None, check=True, capture=True):
    """执行命令"""
    try:
        if capture:
            result = subprocess.run(
                cmd, shell=True, cwd=cwd,
                capture_output=True, text=True,
                encoding='utf-8', errors='replace'
            )
            return result.returncode, result.stdout, result.stderr
        else:
            subprocess.Popen(
                cmd, shell=True, cwd=cwd,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
            )
            return 0, "", ""
    except Exception as e:
        return -1, "", str(e)

def is_git_repo(path):
    """检查是否为git仓库"""
    git_dir = os.path.join(path, ".git")
    return os.path.exists(git_dir) and os.path.isdir(git_dir)

def get_current_branch(path):
    """获取当前分支"""
    code, stdout, _ = run_cmd("git branch --show-current", cwd=path)
    if code == 0 and stdout.strip():
        return stdout.strip()
    # 可能是 detached HEAD
    code, stdout, _ = run_cmd("git rev-parse --short HEAD", cwd=path)
    if code == 0:
        return f"HEAD (detached at {stdout.strip()})"
    return None

def get_remote_branches(path):
    """获取远程分支列表"""
    code, stdout, _ = run_cmd("git branch -r", cwd=path)
    if code != 0:
        return []
    branches = []
    for line in stdout.split('\n'):
        line = line.strip()
        if line and 'HEAD' not in line and '->' not in line:
            branch = line.replace('origin/', '').strip()
            if branch:
                branches.append(branch)
    return branches

def get_repo_info(path):
    """获取仓库信息"""
    info = {
        "is_git_repo": False,
        "has_remote": False,
        "remote_url": "",
        "current_branch": "",
        "remote_branches": []
    }

    info["is_git_repo"] = is_git_repo(path)

    if info["is_git_repo"]:
        info["current_branch"] = get_current_branch(path)
        info["remote_branches"] = get_remote_branches(path)

        # 检查远程仓库
        code, stdout, _ = run_cmd("git remote get origin", cwd=path)
        if code == 0 and stdout.strip():
            info["has_remote"] = True
            info["remote_url"] = stdout.strip()

    return info

def check_gh_installed():
    """检查gh是否安装"""
    code, stdout, _ = run_cmd("gh --version")
    return code == 0

def get_files_to_upload(base_path):
    """获取要上传的文件（排除.git和脚本自身）"""
    files = []
    script_name = os.path.basename(__file__)

    for root, dirs, filenames in os.walk(base_path):
        # 跳过.git目录
        if '.git' in dirs:
            dirs.remove('.git')

        # 跳过__pycache__
        if '__pycache__' in dirs:
            dirs.remove('__pycache__')

        for filename in filenames:
            # 跳过脚本自身
            if filename == script_name:
                continue

            filepath = os.path.join(root, filename)
            rel_path = os.path.relpath(filepath, base_path)
            files.append(rel_path)

    return files

def input_with_default(prompt, default=""):
    """带默认值的输入"""
    if default:
        return input(f"{prompt} [{default}]: ").strip() or default
    return input(f"{prompt}: ").strip()

def confirm(prompt, default=True):
    """确认提示"""
    suffix = "Y/n" if default else "y/N"
    while True:
        resp = input(f"{prompt} [{suffix}]: ").strip().lower()
        if not resp:
            return default
        if resp in ('y', 'yes'):
            return True
        if resp in ('n', 'no'):
            return False
        print("  请输入 y 或 n")

def checkbox_input(options, title="请选择"):
    """复选框选择"""
    selected = set()

    while True:
        print(f"\n{Colors.CYAN}{Colors.BOLD}{title}{Colors.RESET}")
        print(Colors.DIM + "─" * 40 + Colors.RESET)

        for i, option in enumerate(options):
            checkbox = "[✓]" if i in selected else "[ ]"
            print(f"  {i + 1}. {checkbox} {option}")

        print(f"\n  {Colors.YELLOW}按数字选择/取消，0 确认完成{Colors.RESET}")

        try:
            choice = input(f"\n{Colors.BOLD}请选择: {Colors.RESET}").strip()
            if choice == "0":
                break
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                if idx in selected:
                    selected.remove(idx)
                else:
                    selected.add(idx)
            else:
                print_warning("无效选项")
        except ValueError:
            print_warning("请输入有效数字")

    return [options[i] for i in sorted(selected)]

def main():
    print_banner()

    # 获取当前目录
    base_path = os.getcwd()
    print_section("当前目录")
    print(f"  {Colors.WHITE}{base_path}{Colors.RESET}")

    # 获取仓库信息
    repo_info = get_repo_info(base_path)

    print_section("仓库状态检测")

    if repo_info["is_git_repo"]:
        print_success("已是Git仓库")
        print_info(f"当前分支: {repo_info['current_branch']}")
        if repo_info["has_remote"]:
            print_info(f"远程仓库: {repo_info['remote_url']}")
        else:
            print_warning("未配置远程仓库")
    else:
        print_warning("不是Git仓库，将自动初始化")

    # 检查gh CLI
    if not check_gh_installed():
        print_error("GitHub CLI (gh) 未安装")
        print(f"\n  请先安装 gh CLI: {Colors.CYAN}https://cli.github.com{Colors.RESET}")
        sys.exit(1)

    print_success("GitHub CLI 已安装")

    # ===== 输入配置 =====
    print_section("配置信息")

    # 仓库名称
    if repo_info["has_remote"]:
        # 从远程URL提取仓库名
        remote_url = repo_info["remote_url"]
        match = re.search(r'/([^/]+?)(?:\.git)?$', remote_url)
        default_repo = match.group(1) if match else ""
    else:
        # 使用当前目录名
        default_repo = os.path.basename(base_path)

    repo_name = input_with_default("仓库名称", default_repo)

    # 分支名称
    default_branch = repo_info["current_branch"] or "main"
    branch_name = input_with_default("分支名称", default_branch)

    # 提交信息
    print()
    commit_message = input_with_default("提交信息", "Update files")

    # ===== 准备上传文件 =====
    print_section("待上传文件")
    files = get_files_to_upload(base_path)

    if not files:
        print_warning("没有需要上传的文件")
        sys.exit(0)

    print_info(f"共 {len(files)} 个文件")

    # 显示部分文件列表
    max_show = 10
    for f in files[:max_show]:
        print_info(f"  - {f}")
    if len(files) > max_show:
        print_info(f"  ... 还有 {len(files) - max_show} 个文件")

    if not confirm("确认上传这些文件", True):
        print("已取消")
        sys.exit(0)

    # ===== 执行操作 =====
    print_section("执行操作")

    # 1. 初始化仓库
    if not repo_info["is_git_repo"]:
        print_info("[1/5] 初始化Git仓库...")
        code, stdout, stderr = run_cmd("git init", cwd=base_path)
        if code == 0:
            print_success("Git仓库初始化成功")
        else:
            print_error(f"初始化失败: {stderr}")
            sys.exit(1)
    else:
        print_info("[1/5] Git仓库已存在，跳过初始化")

    # 2. 设置分支
    print_info(f"[2/5] 设置分支: {branch_name}...")
    code, _, stderr = run_cmd(f"git branch -M {branch_name}", cwd=base_path)
    if code == 0:
        print_success(f"分支已设为: {branch_name}")
    else:
        # 分支可能已存在，尝试切换
        code, _, _ = run_cmd(f"git checkout -b {branch_name}", cwd=base_path)
        if code == 0:
            print_success(f"创建并切换到分支: {branch_name}")
        else:
            print_error(f"设置分支失败: {stderr}")

    # 3. 配置远程仓库
    if not repo_info["has_remote"]:
        print_info("[3/5] 创建并配置远程仓库...")

        # 检查仓库是否已存在
        code, stdout, _ = run_cmd(f"gh repo view {repo_name}", cwd=base_path)
        if code == 0:
            print_warning(f"仓库 {repo_name} 已存在")
            remote_url = f"https://github.com/{repo_name}.git"
        else:
            # 创建新仓库
            print_info(f"创建GitHub仓库: {repo_name}")
            code, stdout, stderr = run_cmd(
                f'gh repo create {repo_name} --private --source=. --push=false',
                cwd=base_path
            )
            if code == 0:
                print_success("GitHub仓库创建成功")
                remote_url = f"https://github.com/{repo_name}.git"
            else:
                # 尝试使用其他方式
                code, stdout, stderr = run_cmd(
                    f'echo "" | gh repo create {repo_name} --private',
                    cwd=base_path
                )
                if code == 0:
                    print_success("GitHub仓库创建成功")
                    remote_url = f"https://github.com/{repo_name}.git"
                else:
                    print_error(f"创建仓库失败: {stderr or stdout}")
                    # 尝试获取已存在的仓库URL
                    code, remote_url, _ = run_cmd(
                        f"gh repo view {repo_name} --json url -q .url",
                        cwd=base_path
                    )
                    if code == 0:
                        remote_url = remote_url.strip()
                        print_warning(f"使用已有仓库: {remote_url}")
                    else:
                        sys.exit(1)

        # 添加远程仓库
        code, _, stderr = run_cmd(f"git remote add origin {remote_url}", cwd=base_path)
        if code == 0:
            print_success(f"远程仓库已添加: origin")
        else:
            if "already exists" in stderr:
                print_warning("远程仓库已存在")
            else:
                print_error(f"添加远程仓库失败: {stderr}")

    # 检查分支是否存在于远程
    remote_branches = get_remote_branches(base_path)
    is_new_branch = branch_name not in remote_branches

    # 4. 添加文件
    print_info("[4/5] 添加文件到暂存区...")
    code, stdout, stderr = run_cmd("git add .", cwd=base_path)
    if code == 0:
        print_success("文件添加成功")
    else:
        print_error(f"添加文件失败: {stderr}")
        sys.exit(1)

    # 5. 提交
    print_info("[5/5] 提交文件...")
    escaped_msg = commit_message.replace('"', '\\"')
    code, stdout, stderr = run_cmd(f'git commit -m "{escaped_msg}"', cwd=base_path)

    if code == 0:
        # 提取提交哈希
        match = re.search(r'\[([^\]]+)\] ([^\n]+)', stdout)
        if match:
            print_success(f"提交成功: {match.group(2)[:50]}")
        else:
            print_success("提交成功")
    else:
        if "nothing to commit" in stderr.lower() or "nothing to commit" in stdout.lower():
            print_warning("没有需要提交的内容")
        else:
            print_error(f"提交失败: {stderr or stdout}")
            sys.exit(1)

    # 6. 推送
    print_section("推送远程")

    if is_new_branch:
        print_info(f"首次推送分支 {branch_name}...")
        code, stdout, stderr = run_cmd(f"git push -u origin {branch_name}", cwd=base_path)
    else:
        print_info(f"推送分支 {branch_name}...")
        code, stdout, stderr = run_cmd(f"git push origin {branch_name}", cwd=base_path)

    if code == 0:
        print_success("推送成功!")
        print(f"\n{Colors.GREEN}{Colors.BOLD}╔═══════════════════════════════════════════════════════════╗")
        print("║                    🎉 推送完成!                             ║")
        print(f"╚═══════════════════════════════════════════════════════════╝{Colors.RESET}")

        # 显示仓库链接
        code, url, _ = run_cmd(f"gh repo view {repo_name} --json url -q .url", cwd=base_path)
        if code == 0:
            repo_url = url.strip()
            print(f"\n  仓库地址: {Colors.CYAN}{repo_url}{Colors.RESET}")
            print(f"  分支: {Colors.GREEN}{branch_name}{Colors.RESET}")
    else:
        error_msg = stderr or stdout
        if "rejected" in error_msg.lower() or "conflict" in error_msg.lower():
            print_error("推送被拒绝，可能有冲突")
            print_info("请先拉取远程更新: git pull origin " + branch_name)
        elif "no upstream branch" in error_msg.lower():
            print_warning("推送失败，尝试设置上游后重试...")
            code, _, _ = run_cmd(f"git push --set-upstream origin {branch_name}", cwd=base_path)
            if code == 0:
                print_success("推送成功!")
            else:
                print_error(f"推送失败: {error_msg}")
        else:
            print_error(f"推送失败: {error_msg}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}已取消{Colors.RESET}")
        sys.exit(0)
