import requests
import json


def calculate_total_sum():
    url = "https://nario-manager.byted.org/psm_scene/scene_meta_perform"
    params = {
        "business_id": "666",
        "page": "1",
        "page_size": "400",
        "sort_mode": "desc",
        "sort_option": "update_time"
    }

    headers = {
        "accept": "application/json",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "content-type": "application/json",
        "sec-ch-ua": '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        "FTF-Cookie-accessToken": "74b420dd43fae3519e8b662c67c5b1b2dc777091"  # ❗ 注意安全，别暴露生产 token
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # 抛出 HTTP 错误（如 403、404）
        data = response.json()

        # 解析 total 字段
        card_list = data.get("data", {}).get("scene_meta_card_list", [])
        numbers = [item.get("sourceCounter", {}).get("total", 0) for item in card_list if
                   isinstance(item.get("sourceCounter", {}).get("total", 0), (int, float))]

        print("提取的 numbers 值:", numbers)
        total_sum = sum(numbers)
        print("数据总和:", total_sum)
        return total_sum

    except requests.exceptions.RequestException as e:
        print("请求失败:", e)
        return 0
    except Exception as e:
        print("解析失败:", e)
        return 0


# 执行
calculate_total_sum()
