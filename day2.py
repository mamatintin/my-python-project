try:
    # 可能出错的代码
    pass
except 具体异常 as e:
    # 捕获错误并处理
    pass
else:
    # 无异常时执行
    pass
finally:
    # 无论是否异常都执行
    pass

# try:
#     num = int(input("请输入一个整数："))
#     print("你输入的整数平方是：", num**2)
# except ValueError:
#     print("输入无效，请输入一个整数。")
# except Exception as e:
#     print("发生了一个错误：", e)
# else:
#     print("输入有效，程序执行成功。")
# finally:
#     print("程序执行完毕。")




# for 循环 else 练习
# 循环高阶 for else 练习
# nums = [1,3,5,7,9]
# for n in nums:
#     if n == 6:
#         print("找到了6")
#         break
# else:
#     # 没触发break才会走到这里
#     print("遍历完了，列表里没有6")
    

# 简易文本处理练习脚本
def count_txt_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.readlines()
        
        # 循环高阶：过滤空行
        valid_lines = [line.strip() for line in content if line.strip()]
        
        print(f"文件总行数：{len(content)}")
        print(f"去除空行后有效行数：{len(valid_lines)}")
        # print("程序继续执行，未被异常中断", content)
        return valid_lines

    except FileNotFoundError:
        print("❌ 文件不存在，检查文件名！")
    except UnicodeDecodeError:
        print("❌ 编码错误，改用utf-8文件")

# 使用：同目录建 a.txt 随便写几行
count_txt_file("a.txt")
