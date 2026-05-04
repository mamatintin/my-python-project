import os
import pandas as pd

def batch_merge_quality_excel(folder_path, sheet_name=0, output_name="5月质检汇总分析表.xlsx"):
    # 1. 【关键修正】只合并你指定的3张质检表
    target_files = [
        "来料质检_5月1日.xlsx",
        "制程巡检_5月1日.xlsx",
        "成品抽检_5月1日.xlsx"
    ]
    
    excel_files = []
    for file in os.listdir(folder_path):
        # 只保留目标文件，同时排除临时文件
        if file in target_files and not file.startswith("~$"):
            excel_files.append(os.path.join(folder_path, file))
    
    if not excel_files:
        print("❌ 未找到目标质检文件")
        return

    # 2. 逐个读取并拼接
    df_list = []
    for file_path in excel_files:
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            df["来源文件"] = os.path.basename(file_path)
            df_list.append(df)
            print(f"✅ 读取成功：{os.path.basename(file_path)}，共{len(df)}行")
        except Exception as e:
            print(f"⚠️ 读取失败：{os.path.basename(file_path)}，错误：{e}")

    if not df_list:
        print("❌ 无有效数据可合并")
        return

    # 3. 合并数据并计算质检指标
    merged_df = pd.concat(df_list, ignore_index=True)
    merged_df["合格率"] = (merged_df["合格数"] / merged_df["检验数"]).round(4)
    merged_df["不良率"] = (merged_df["不良数"] / merged_df["检验数"]).round(4)
    print(f"\n📊 合并完成！总数据：{len(merged_df)}行，{len(merged_df.columns)}列")

    # 4. 输出汇总表
    output_path = os.path.join(folder_path, output_name)
    merged_df.to_excel(output_path, index=False)
    print(f"✅ 已生成分析汇总表：{output_path}")

    # 5. 输出全局统计报表
    total_inspect = merged_df["检验数"].sum()
    total_pass = merged_df["合格数"].sum()
    total_fail = merged_df["不良数"].sum()
    total_pass_rate = (total_pass / total_inspect).round(4)
    print(f"\n📈 全局质检统计：")
    print(f"总检验数：{total_inspect}")
    print(f"总合格数：{total_pass}")
    print(f"总不良数：{total_fail}")
    print(f"整体合格率：{total_pass_rate:.2%}")

# ---------------------- 运行 ----------------------
if __name__ == "__main__":
    batch_merge_quality_excel(
        folder_path=".",  # 当前文件夹
        output_name="5月质检汇总分析表.xlsx"
    )