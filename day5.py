# 导入库 别名 np 行业固定写法
import numpy as np

# 1. 创建数组
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([6,7,8,9,10])

# 2. 基础四则运算（整体批量计算，不用循环）
print("数组相加：", arr1 + arr2)
print("数组相乘：", arr1 * arr2)
print("所有元素平方：", arr1 ** 2)

# 3. 统计计算
print("求和：", arr1.sum())
print("平均值：", arr1.mean())
print("最大值：", arr1.max())
print("最小值：", arr1.min())

# 4. 生成连续数字、等差数组
arr3 = np.arange(1, 11)   # 1~10
print("1到10数组：", arr3)


import pandas as pd

# 读取表格
df = pd.read_excel("员工数据.xlsx")

print("===== V1 逐行批量遍历 =====")
# 批量遍历每一行数据
for index, row in df.iterrows():
    name = row["姓名"]
    age = row["年龄"]
    job = row["职业"]
    print(f"姓名：{name}，年龄：{age}，职业：{job}")


import pandas as pd
import numpy as np

df = pd.read_excel("员工数据.xlsx")

# 新增一列：年龄+5 批量加工
df["年龄+5"] = df["年龄"] + 5

# 用numpy做整列统计
age_arr = np.array(df["年龄"])
print("===== V2 批量计算+统计 =====")
print("年龄平均值：", age_arr.mean())
print("年龄总和：", age_arr.sum())

# 保存加工后的表格
df.to_excel("员工数据_批量加工版.xlsx", index=False)
print("批量处理完成，已保存新表")

import pandas as pd
import numpy as np

# 1. 读表
df = pd.read_excel("员工数据.xlsx")

# 2. 批量行筛选：只保留年龄>23
df_filter = df[df["年龄"] > 23]

# 3. 批量新增计算列
df_filter["年龄翻倍"] = df_filter["年龄"] * 2

# 4. 按姓名去重
df_final = df_filter.drop_duplicates(subset=["姓名"], keep="first")

# 5. Numpy 统计
avg_age = np.array(df_final["年龄"]).mean()
print("筛选后平均年龄：", avg_age)

# 6. 保存最终版本
df_final.to_excel("员工数据_最终迭代版.xlsx", index=False)
print("V3完整版：筛选+计算+去重 全部完成")