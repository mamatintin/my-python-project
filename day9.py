import os

# 要批量创建的文件夹名列表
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

# 批量创建
for folder in folders:
    if not os.path.exists(folder):
        os.mkdir(folder)
        print(f"✅ 创建成功：{folder}")
    else:
        print(f"📂 已存在：{folder}")


import os

# 目标文件夹（当前目录）
path = "."

# 遍历文件
for file in os.listdir(path):
    # 只处理py文件，排除文件夹
    if os.path.isfile(file) and file.endswith(".py"):
        # 旧文件名 → 自定义新文件名，可自己改规则
        old_name = file
        # 示例：把原有文件统一重命名
        # new_name = f"0504_{old_name}"  # 加日期前缀
        # 你可以按需自己改规则
        # os.rename(old_name, new_name)
        print(f"待重命名：{old_name}")