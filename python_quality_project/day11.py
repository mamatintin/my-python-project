# 制程良率自动计算工具 - QE/品质专用
def calculate_yield(batch_data):
    total_good = 0      # 总良品
    total_defect = 0    # 总不良
    yield_list = []     # 存放每批次良率

    for batch, good, defect in batch_data:
        total = good + defect
        # 计算单批次良率
        yield_rate = (good / total) * 100
        yield_list.append(yield_rate)
        total_good += good
        total_defect += defect
        print(f"批次{batch} | 良品:{good} | 不良:{defect} | 良率:{yield_rate:.2f}%")

    # 整体统计
    all_total = total_good + total_defect
    avg_yield = sum(yield_list) / len(yield_list)

    print("===== 整体制程统计 =====")
    print(f"总生产数：{all_total}")
    print(f"总良品数：{total_good}")
    print(f"总不良数：{total_defect}")
    print(f"整体良率：{(total_good/all_total)*100:.2f}%")
    print(f"批次平均良率：{avg_yield:.2f}%")

# 在这里修改成你工厂真实批次数据：(批次号, 良品数, 不良数)
if __name__ == "__main__":
    production_data = [
        ("A01", 485, 15),
        ("A02", 492, 8),
        ("A03", 478, 22),
        ("A04", 500, 5)
    ]
    calculate_yield(production_data)