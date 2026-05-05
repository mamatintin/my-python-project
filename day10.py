import re

# 1. 提取数字
text = "质检编号：Q20260504，不良数量：8"
nums = re.findall(r"\d+", text)
print("提取数字：", nums)

# 2. 提取字母+编号
code = re.findall(r"Q\d+", text)
print("提取质检编号：", code)


import re

def extract_key_info(log_text):
    # 正则规则：提取日期、产品编号、不良原因
    rule_date = r"\d{4}-\d{1,2}-\d{1,2}"   # 匹配 2026-05-04
    rule_code = r"[A-Z]+\d+"               # 匹配产品编号 Q12345
    rule_bad = r"不良原因：.+?"

    date_list = re.findall(rule_date, log_text)
    code_list = re.findall(rule_code, log_text)
    bad_list = re.findall(rule_bad, log_text)

    print("提取日期：", date_list)
    print("提取产品编号：", code_list)
    print("提取不良信息：", bad_list)

# 模拟工厂质检日志
log = """
2026-05-04 产线SMT-A
产品编号P30561 检验异常
不良原因：锡膏偏移
2026-05-04 产线组装线
产品编号C20882 检验异常
不良原因：外壳刮花
"""

# 调用工具
extract_key_info(log)