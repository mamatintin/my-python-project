# 导入库
from openpyxl import Workbook

# 1. 创建工作簿
wb = Workbook()

# 2. 获取当前工作表
ws = wb.active
ws.title = "学生信息"  # 改工作表名

# 3. 写入单行数据
ws["A1"] = "姓名"
ws["B1"] = "年龄"
ws["C1"] = "城市"

# 4. 逐行写入多条数据
data = [
    ["张三", 22, "广州"],
    ["李四", 21, "深圳"],
    ["王五", 23, "东莞"]
]

for row in data:
    ws.append(row)

# 5. 保存文件
wb.save("学生数据.xlsx")
print("Excel写入完成！")