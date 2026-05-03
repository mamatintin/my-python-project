# # 导入库
# from openpyxl import Workbook

# # 1. 创建工作簿
# wb = Workbook()

# # 2. 获取当前工作表
# ws = wb.active
# ws.title = "学生信息"  # 改工作表名

# # 3. 写入单行数据
# # ws["A1"] = "姓名"
# # ws["B1"] = "年龄"
# # ws["C1"] = "城市"

# # # 4. 逐行写入多条数据
# # data = [
# #     ["张三", 22, "广州"],
# #     ["李四", 21, "深圳"],
# #     ["王五", 23, "东莞"]
# # ]

# # for row in data:
# #     ws.append(row)

# # # 5. 保存文件
# # wb.save("学生数据.xlsx")
# # print("Excel写入完成！")

# from openpyxl import load_workbook

# # 1. 加载已存在的Excel文件
# wb = load_workbook("学生数据.xlsx")

# # 2. 选择工作表
# ws = wb["学生信息"]

# # 3. 逐行读取打印
# print("读取Excel内容：")
# for row in ws.iter_rows(values_only=True):
#     print(row)

# 1. 先创建并保存Excel文件（必须先运行这段！）
from openpyxl import Workbook

# 创建工作簿
wb = Workbook()
# 获取默认工作表
ws = wb.active
ws.title = "我的数据表"

# 写入数据
ws["A1"] = "姓名"
ws["B1"] = "年龄"
ws["C1"] = "职业"

# 保存文件（这一步会生成 测试表格.xlsx）
wb.save("测试表格.xlsx")
print("Excel文件创建成功！")