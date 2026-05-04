import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment

# ---------------------- 1. 通用表头（工厂质检通用字段） ----------------------
headers = ["日期", "生产线", "产品型号", "检验数", "合格数", "不良数", "不良原因", "检验员"]

# ---------------------- 2. 来料质检_5月1日.xlsx ----------------------
incoming_data = [
    ["2026-05-01", "SMT-A线", "PCB主板", 200, 195, 5, "锡膏印刷偏移", "张三"],
    ["2026-05-01", "SMT-B线", "电容C0805", 500, 498, 2, "极性反贴", "李四"],
    ["2026-05-01", "SMT-C线", "电阻0603", 300, 297, 3, "阻值超差", "王五"],
]
df_incoming = pd.DataFrame(incoming_data, columns=headers)
df_incoming.to_excel("来料质检_5月1日.xlsx", index=False)

# ---------------------- 3. 制程巡检_5月1日.xlsx ----------------------
process_data = [
    ["2026-05-01", "组装线1", "电源适配器", 150, 147, 3, "外壳刮花", "赵六"],
    ["2026-05-01", "组装线2", "锂电池包", 120, 118, 2, "电芯虚焊", "孙七"],
    ["2026-05-01", "组装线3", "控制板", 180, 179, 1, "插件漏插", "周八"],
]
df_process = pd.DataFrame(process_data, columns=headers)
df_process.to_excel("制程巡检_5月1日.xlsx", index=False)

# ---------------------- 4. 成品抽检_5月1日.xlsx ----------------------
final_data = [
    ["2026-05-01", "包装线", "成品电源", 100, 98, 2, "外观丝印模糊", "吴九"],
    ["2026-05-01", "老化测试线", "成品电池", 80, 79, 1, "放电不良", "郑十"],
]
df_final = pd.DataFrame(final_data, columns=headers)
df_final.to_excel("成品抽检_5月1日.xlsx", index=False)

print("✅ 3张质检表已全部生成完成！")
print("📂 文件列表：")
print("- 来料质检_5月1日.xlsx")
print("- 制程巡检_5月1日.xlsx")
print("- 成品抽检_5月1日.xlsx")