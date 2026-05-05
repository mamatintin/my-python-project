import os
import re
from pathlib import Path

# ======================== 第一部分：创建文件夹 ========================
print("=" * 50)
print("📁 开始创建文件夹...")
print("=" * 50)

folders = [
    "Day1_基础语法",
    "Day2_循环练习",
    "Day3_列表字典",
    "Day7_Git仓库管理",
    "Day8_Pandas报表",
    "Day9_文件自动化",
    "工厂质检脚本",
    "待完善代码"
]

for folder in folders:
    if not os.path.exists(folder):
        os.mkdir(folder)
        print(f"✅ 创建成功：{folder}")
    else:
        print(f"📂 已存在：{folder}")


# ======================== 第二部分：重命名文件 ========================
print("\n" + "=" * 50)
print("🔄 文件重命名工具")
print("=" * 50)

# 当前目录
path = "."

# 重命名规则选项
def rename_rule_1(filename):
    """规则1：去除Untitled前缀，统一小写"""
    if filename.startswith("Untitled-"):
        return None  # 跳过
    return filename.lower() if filename[0].isupper() else filename

def rename_rule_2(filename):
    """规则2：添加日期前缀 (0504_)"""
    return f"0504_{filename}"

def rename_rule_3(filename):
    """规则3：规范命名 (day+数字_描述)"""
    # 匹配 day数字 或 day数字描述
    match = re.match(r'day(\d+)', filename, re.IGNORECASE)
    if match:
        day_num = match.group(1)
        rest = filename[len(match.group(0)):]
        # 去掉多余的下划线和后缀
        rest = rest.lstrip('_').replace('.py', '')
        if rest:
            return f"day{day_num}_{rest}.py"
        else:
            return f"day{day_num}.py"
    return filename

# 选择使用的规则
ACTIVE_RULE = rename_rule_3  # 改为 rename_rule_1, rename_rule_2, rename_rule_3

# 遍历并显示待重命名的文件
print("\n📋 检测到以下可重命名的Python文件：\n")
files_to_rename = []

for file in sorted(os.listdir(path)):
    file_path = os.path.join(path, file)
    # 只处理py文件，排除文件夹
    if os.path.isfile(file_path) and file.endswith(".py"):
        new_name = ACTIVE_RULE(file)
        if new_name and new_name != file:
            files_to_rename.append((file, new_name))
            print(f"  {file:<30} ➜ {new_name}")
        else:
            print(f"  {file:<30} (无需修改)")

# 确认并执行重命名
print(f"\n共有 {len(files_to_rename)} 个文件待重命名")
if files_to_rename:
    confirm = input("\n是否执行重命名？(y/n): ").strip().lower()
    if confirm == 'y':
        for old_name, new_name in files_to_rename:
            try:
                os.rename(old_name, new_name)
                print(f"✅ {old_name} ➜ {new_name}")
            except Exception as e:
                print(f"❌ {old_name} 失败: {e}")
        print("\n✨ 重命名完成！")
    else:
        print("⏭️  已取消操作")
else:
    print("\n✨ 无需重命名的文件")