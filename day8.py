import os
import pandas as pd

def batch_merge_excel(folder_path, sheet_name=0, output_name="合并结果.xlsx"):
    """
    批量合并文件夹下所有同格式Excel文件
    :param folder_path: Excel文件所在文件夹路径
    :param sheet_name: 要读取的工作表名/索引，默认0（第一个工作表）
    :param output_name: 合并后输出的文件名
    """
    # 1. 收集所有Excel文件路径
    excel_files = []
    for file in os.listdir(folder_path):
        if file.endswith((".xlsx", ".xls")) and not file.startswith("~$"):  # 排除临时文件
            excel_files.append(os.path.join(folder_path, file))
    
    if not excel_files:
        print("❌ 文件夹内未找到Excel文件")
        return

    # 2. 逐个读取文件并拼接
    df_list = []
    for file_path in excel_files:
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            # 新增一列，标记数据来源文件（质检场景可标记为「报表来源/日期」）
            df["来源文件"] = os.path.basename(file_path)
            df_list.append(df)
            print(f"✅ 成功读取：{os.path.basename(file_path)}，共{len(df)}行数据")
        except Exception as e:
            print(f"⚠️ 读取失败：{os.path.basename(file_path)}，错误：{e}")

    if not df_list:
        print("❌ 无有效数据可合并")
        return

    # 3. 合并所有DataFrame
    merged_df = pd.concat(df_list, ignore_index=True)
    print(f"\n📊 合并完成！总数据量：{len(merged_df)}行，{len(merged_df.columns)}列")

    # 4. 输出合并后的Excel
    output_path = os.path.join(folder_path, output_name)
    merged_df.to_excel(output_path, index=False)
    print(f"✅ 已保存合并文件至：{output_path}")

# ---------------------- 调用示例 ----------------------
if __name__ == "__main__":
    # 这里填你的文件夹路径（直接复制当前文件夹路径即可，Windows可在地址栏复制）
    target_folder = "."  # "." 表示当前脚本所在文件夹，和你的文件列表在同一目录
    batch_merge_excel(
        folder_path=target_folder,
        sheet_name=0,  # 如果你的质检表都在第一个工作表，直接用0；如果是固定工作表名，比如"质检记录"，就填字符串
        output_name="mamatintin的工厂质检汇总表.xlsx"
    )




