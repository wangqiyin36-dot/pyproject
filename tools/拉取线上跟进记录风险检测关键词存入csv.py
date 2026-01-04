import requests
import json
import time
import csv


def reformatted(headers):
    """更新headers中的时间戳"""
    current_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
    current_date = time.strftime("%Y-%m-%d")
    print("current_time", current_time)
    headers["x-date"] = current_time


def fetch_and_extract_data():
    """获取并解析ContentNoteletChildren和KeyProgress中的plain_text内容"""
    url = 'https://csm.bytedance.net/api/follow?Action=ListCustomerFollow'
    headers = {
        'accept': 'application/json',
        'accept-language': 'zh-CN,zh;q=0.9',
        "referer": 'https://csm.bytedance.net/customer/follow-up',
        'x-tt-env': 'boe_self_testing_i08z7d',
        'x-date': '2025-06-10T22:44:54.309Z',
        # 请替换为有效Cookie
        'cookie': 'people-lang=zh; X-EPS-AUTH-TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJVc2VySW5mbyI6eyJOYW1lIjoi546L5aWH6ZO2IiwiRW5OYW1lIjoiUWl5aW4gV2FuZyIsIkF2YXRhclVybCI6Imh0dHBzOi8vczEtaW1maWxlLmZlaXNodWNkbi5jb20vc3RhdGljLXJlc291cmNlL3YxL3YzXzAwbG9fZDRkZGUxZGQtMjk1Yy00NTk2LTlhOTItZjJlNmZjYWNjMmJnfj9pbWFnZV9zaXplPTcyeDcyXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9aW1hZ2VcdTAwMjZzdGlja2VyX2Zvcm1hdD0ud2VicCIsIkVtYWlsIjoid2FuZ3FpeWluQGJ5dGVkYW5jZS5jb20iLCJFbXBsb3llZU51bWJlciI6IjU4MTk2ODAiLCJMYXJrVXNlcklkIjoiYmMxNzVkOTMiLCJSZWZyZXNoVG9rZW4iOiIiLCJPcmlnaW5Vc2VySW5mbyI6bnVsbH0sImlzcyI6ImVwc19hdXRoIiwiZXhwIjoxNzUwOTI5MDE5LCJpYXQiOjE3NDgzMzcwMTl9.Xg7dkriFg0aEPKnDei_J5JMdb6UKInp1sQEJH_5IjGk; titan_passport_id=cn/bytedance/314e6479-614b-4954-a8c0-85fd3769447c; bd_sso_3b6da9=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDk3OTcyMjUsImlhdCI6MTc0OTE5MjQyNSwiaXNzIjoic3NvLmJ5dGVkYW5jZS5jb20iLCJzdWIiOiJjZDFreTRnbDZxbWt3bGd2N3dtaCIsInRlbmFudF9pZCI6ImhncTN0Y2NwM2kxc2pqbjU4emlrIn0.qCHE3pAk_KnhfxrJMJwwI1BpnKkzgkxrzhGqBcUduI0BEbMbmtuo5fLVpbQkrdmeg_kFP1kbGlZKVUXsavCI7WKa-dP75OrmRODXq77LmZVeNxCyoj9USVV0dVtsE4qRgimFCpIBH4bXLGGhpX8EjtBz_-NFLE9D8NSbN1wdhy8CW7D3dGwpPV4vh5J6PNQroV4YHebabXUpVoD2UpbSbHNzr4vtBYOMEpZSRHkC8TenfMbEfA0BEHVGGuiHeBSIqzkDClIcBO7pzaiW_VikhcMcbtntS_c1S17wc8S8-hq5gDPCQ7Q6miy5jLaxQEqRIRMR63J-cpGlQiZCyNFADA'
    }
    reformatted(headers)
    payload = {
        "Orders": [{"Field": "CreateTime", "Order": "DESC"}, {"Field": "NoteId", "Order": "ASC"}],
        "PageNo": 1,
        "PageSize": 1000
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

        result_list = []
        # 检查API响应结构
        if "Result" not in data or "List" not in data["Result"]:
            print("❌ 响应中缺少Result或List字段")
            return None

        list_data = data["Result"]["List"]
        if not isinstance(list_data, list) or len(list_data) == 0:
            print("❌ List字段为空或非列表类型")
            return None

        for item in list_data:
            if not isinstance(item, dict):
                print(f"🚫 跳过非字典项: {type(item)}")
                continue

            # 解析并拼接ContentNoteletChildren中的plain_text
            content_children_str = item.get("ContentNoteletChildren", "[]")
            try:
                content_children = json.loads(content_children_str)
                content_text = " ".join([
                    child.get("plain_text", "").strip()
                    for child in content_children
                    if isinstance(child, dict) and child.get("plain_text")
                ])
            except json.JSONDecodeError:
                print(f"⚠️ 解析ContentNoteletChildren失败: {content_children_str[:50]}...")
                content_text = ""

            # 解析并拼接KeyProgress中的plain_text
            key_progress_str = item.get("KeyProgress", "[]")
            try:
                key_progress_list = json.loads(key_progress_str)
                progress_text = " ".join([
                    child.get("plain_text", "").strip()
                    for child in key_progress_list
                    if isinstance(child, dict) and child.get("plain_text")
                ])
            except json.JSONDecodeError:
                print(f"⚠️ 解析KeyProgress失败: {key_progress_str[:50]}...")
                progress_text = ""

            # 仅当两者都有内容时添加到结果
            if content_text or progress_text:
                result_list.append({
                    "content_notelet_text": content_text,
                    "key_progress_text": progress_text
                })

        print(f"✅ 成功解析 {len(result_list)} 条数据")
        return result_list if result_list else None

    except requests.exceptions.RequestException as e:
        print(f"❌ 请求失败: {str(e)}")
        return None
    except Exception as e:
        print(f"❌ 数据处理失败: {str(e)}")
        return None


def save_to_csv(data_list, filename="output.csv"):
    """将数据保存到CSV文件的input列"""
    if not data_list:
        print("❌ 没有数据可保存")
        return False

    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            # 写入表头
            writer.writerow(["input"])

            # 写入数据
            for item in data_list:
                # 拼接content_notelet_text和key_progress_text
                combined_text = f"{item['content_notelet_text']} {item['key_progress_text']}".strip()
                writer.writerow([combined_text])

        print(f"✅ 成功保存 {len(data_list)} 条数据到 {filename}")
        return True
    except Exception as e:
        print(f"❌ 保存CSV失败: {str(e)}")
        return False


if __name__ == "__main__":
    # 获取数据
    data = fetch_and_extract_data()

    # 保存到CSV
    if data:
        save_to_csv(data)
