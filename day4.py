# import pandas as pd

# # 读取Excel文件
# df = pd.read_excel("测试表格.xlsx")

# # 查看前5行
# print("===== 表格前5行 =====")
# print(df.head())

# # 查看表格基本信息
# print("\n===== 表格基本信息 =====")
# print(df.info())

# # 查看统计描述
# print("\n===== 数据统计 =====")
# print(df.describe())
import pandas as pd

# 构造测试数据
data = {
    "姓名":["张三","李四","王五","张三","赵六"],
    "年龄":[22,25,23,22,28],
    "职业":["工程师","运营","设计","工程师","产品"]
}
df = pd.DataFrame(data)

# 保存为Excel
df.to_excel("员工数据.xlsx", index=False)
print("测试Excel已生成")


import pandas as pd
df = pd.read_excel("员工数据.xlsx")

# 筛选年龄大于23岁的人
res1 = df[df["年龄"] > 23]
print("年龄大于23岁：")
print(res1)

# 筛选职业是工程师的人
res2 = df[df["职业"] == "工程师"]
print("\n职业是工程师：")
print(res2)

# 年龄>=23 且 职业是运营/产品
res3 = df[(df["年龄"] >= 23) & (df["职业"].isin(["运营","产品"]))]
print("多条件筛选结果：")
print(res3)

import pandas as pd

df = pd.read_excel("员工数据.xlsx")

# 整行去重
df_drop = df.drop_duplicates()

# 按指定列去重（只保留姓名重复的第一条）
df_drop2 = df.drop_duplicates(subset=["姓名"], keep="first")

# 保存去重后的新表格
df_drop2.to_excel("员工数据_去重后.xlsx", index=False)
print("去重完成，已保存新Excel")