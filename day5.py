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