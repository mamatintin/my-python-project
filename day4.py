import pandas as pd

# 读取Excel文件
df = pd.read_excel("测试表格.xlsx")

# 查看前5行
print("===== 表格前5行 =====")
print(df.head())

# 查看表格基本信息
print("\n===== 表格基本信息 =====")
print(df.info())

# 查看统计描述
print("\n===== 数据统计 =====")
print(df.describe())