# -*- coding: utf-8 -*-
# Day13 简易公开数据爬虫
# 功能：采集公开网页文本信息，做数据提取

import requests

def simple_spider(url):
    # 请求网页
    res = requests.get(url)
    # 设置编码，防止乱码
    res.encoding = "utf-8"
    # 获取网页全部文本
    html_text = res.text
    # 打印前500个字符预览
    print("网页公开内容预览：")
    print(html_text[:500])

if __name__ == "__main__":
    # 填公开可访问的网址即可
    target_url = "https://www.baidu.com"
    simple_spider(target_url)