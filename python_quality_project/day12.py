# -*- coding: utf-8 -*-
# Day12 轻量化定时良率统计工具
# 适配QE/品质：自动定时计算各批次良率、汇总报表
# 优化点：代码精简、结构清晰、可复用、带标准注释

import schedule
import time

def yield_calc(batch_list):
    """
    制程良率核心计算函数
    :param batch_list: 批次数据列表 [(批次号, 良品, 不良)]
    :return: None 打印品质统计报表
    """
    total_prod = 0
    total_good = 0
    yield_list = []

    print("========== 批次良率明细 ==========")
    for batch, good, bad in batch_list:
        total = good + bad
        yield_rate = (good / total) * 100
        
        total_prod += total
        total_good += good
        yield_list.append(yield_rate)

        print(f"批次{batch} | 良品{good} | 不良{bad} | 良率{yield_rate:.2f}%")

    # 整体统计
    avg_yield = sum(yield_list) / len(yield_list)
    all_yield = (total_good / total_prod) * 100

    print("\n========== 整体品质汇总 ==========")
    print(f"总投产数：{total_prod}")
    print(f"总良品数：{total_good}")
    print(f"批次平均良率：{avg_yield:.2f}%")
    print(f"整体综合良率：{all_yield:.2f}%\n")


def task_run():
    """定时触发的任务：填入生产数据，执行良率计算"""
    prod_data = [
        ("B01", 490, 10),
        ("B02", 485, 15),
        ("B03", 495, 5)
    ]
    yield_calc(prod_data)


# ------------------- 定时配置 -------------------
# 每1分钟执行一次（测试用）
schedule.every(1).minutes.do(task_run)

# 每天早上8点30自动执行（正式办公用，开启注释即可）
# schedule.every().day.at("08:30").do(task_run)

# 循环守护，持续监听定时任务
if __name__ == "__main__":
    print("定时任务已启动，等待执行...\n")
    while True:
        schedule.run_pending()
        time.sleep(1)