# import matplotlib.pyplot as plt

# # 【固定加这两行】解决中文不显示问题（Windows系统）
# plt.rcParams["font.sans-serif"] = ["SimHei"]  # 设置黑体
# plt.rcParams["axes.unicode_minus"] = False    # 解决负号显示问题

# # 1. 准备数据
# x = [1,2,3,4,5]
# y = [10,20,15,25,30]

# # 2. 绘制折线图
# plt.plot(x, y, linewidth=2)  # linewidth 线宽

# # 3. 【关键】设置标题、坐标轴（必须在show()之前！）
# plt.title("简单折线图", fontsize=16)  # 标题+字体大小
# plt.xlabel("序号", fontsize=12)       # X轴名称
# plt.ylabel("数值", fontsize=12)       # Y轴名称

# # 4. 显示网格（更清晰）
# plt.grid(True, linestyle="--", alpha=0.7)

# # 5. 最后显示图片（所有设置必须在这行之前）
# plt.show()

# import matplotlib.pyplot as plt
# plt.rcParams["font.sans-serif"] = ["SimHei"]
# plt.rcParams["axes.unicode_minus"] = False

# names = ["张三","李四","王五","赵六"]
# ages = [22,25,23,28]

# plt.bar(names, ages)
# plt.title("员工年龄统计", fontsize=16)
# plt.xlabel("姓名", fontsize=12)
# plt.ylabel("年龄", fontsize=12)
# plt.show()

