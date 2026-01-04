import requests
import json
import time

def reformatted(headers):
    """更新headers中的时间戳为当前时间"""
    current_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
    print("current_time", current_time)
    headers["x-date"] = current_time

def fetch_and_extract_data():
    """获取并解析ContentNoteletChildren、KeyProgress和NextPlan中的plain_text内容"""
    url = 'https://csm.bytedance.net/api/follow?Action=ListCustomerFollow'
    headers = {
        'accept': 'application/json',
        'accept-language': 'zh-CN,zh;q=0.9',
        "referer": 'https://csm.bytedance.net/customer/follow-up',
        'x-tt-env': 'boe_self_testing_i08z7d',
        'x-date': '2025-06-10T22:44:54.309Z',
        # 请替换为有效Cookie
        'cookie': 'people-lang=zh; aigc_user_id=2000121572; x-lang=zh-CN; X-EPS-AUTH-TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJVc2VySW5mbyI6eyJOYW1lIjoi546L5aWH6ZO2IiwiRW5OYW1lIjoiUWl5aW4gV2FuZyIsIkF2YXRhclVybCI6Imh0dHBzOi8vczMtaW1maWxlLmZlaXNodWNkbi5jb20vc3RhdGljLXJlc291cmNlL3YxL3YzXzAwbG9fZDRkZGUxZGQtMjk1Yy00NTk2LTlhOTItZjJlNmZjYWNjMmJnfj9pbWFnZV9zaXplPTcyeDcyXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9aW1hZ2VcdTAwMjZzdGlja2VyX2Zvcm1hdD0ud2VicCIsIkVtYWlsIjoid2FuZ3FpeWluQGJ5dGVkYW5jZS5jb20iLCJFbXBsb3llZU51bWJlciI6IjU4MTk2ODAiLCJMYXJrVXNlcklkIjoiYmMxNzVkOTMiLCJSZWZyZXNoVG9rZW4iOiIiLCJPcmlnaW5Vc2VySW5mbyI6bnVsbH0sImlzcyI6ImVwc19hdXRoIiwiZXhwIjoxNzU0NTM3OTcwLCJpYXQiOjE3NTE5NDU5NzB9.WZbePYSoo0X1MdiRvBpYZUbibb9ZuEPrnjUWh-24VNo; titan_passport_id=cn/bytedance/a8508fcd-cfaf-40e6-a6dd-949bf75457a4|ce/bytedance/cc198801-281f-4d33-ba11-396f119c913d; X-Risk-Browser-Id=cf50a14d227b36154f94927983655ef214d46c296c0c58a7d3438d1c3fb7f166; bd_sso_3b6da9=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTI3NDE1OTEsImlhdCI6MTc1MjEzNjc5MSwiaXNzIjoic3NvLmJ5dGVkYW5jZS5jb20iLCJzdWIiOiJjZDFreTRnbDZxbWt3bGd2N3dtaCIsInRlbmFudF9pZCI6ImhncTN0Y2NwM2kxc2pqbjU4emlrIn0.sw13evl5a3XUUodUqiNb6_hHOOgLCDrxWixTDhBjpSErwih8tQ627l_CPx3yy7AYqSJiOsEz4a-gQZv_JKSYY3tPZ3ye2697oToO_9KauhFBaAah_NSFb8zytZ3UzUI7YGr4gnjxaAxXb6FwbOCB5sWUDOrhJya35_j-lfVKLp7bpsreh8Y4Jow-1oQrPYMfQZFRbbdRmXnHjXBdxKWk2-VhBHeS_gHd57QFjV0sPPkQE5I-gKBv9vGTRA_i55jxgL29ETyU85LsQuCPZubV2NFn3A6LLY86FyvSkdQ2hwYWjLMOUCnFixcIl6Qw9FoESRt5uFDbOg9HMNNDp8NwNg'
    }
    reformatted(headers)
    payload = {
        "Orders": [{"Field": "CreateTime", "Order": "DESC"}, {"Field": "NoteId", "Order": "ASC"}],
        "PageNo": 1,
        "PageSize": 100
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

            # 1. 解析并拼接ContentNoteletChildren中的plain_text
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

            # 2. 解析并拼接KeyProgress中的plain_text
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

            # 3. 新增：解析并拼接NextPlan中的plain_text
            next_plan_str = item.get("NextPlan", "[]")
            try:
                next_plan_list = json.loads(next_plan_str)
                next_plan_text = " ".join([
                    plan.get("plain_text", "").strip()
                    for plan in next_plan_list
                    if isinstance(plan, dict) and plan.get("plain_text")
                ])
            except json.JSONDecodeError:
                print(f"⚠️ 解析NextPlan失败: {next_plan_str[:50]}...")
                next_plan_text = ""

            # 当任一字段有内容时添加到结果
            if content_text or progress_text or next_plan_text:
                result_list.append({
                    "content_notelet_text": content_text,
                    "key_progress_text": progress_text,
                    "next_plan_text": next_plan_text  # 新增字段
                })

        print(f"✅ 成功解析 {len(result_list)} 条数据")
        return result_list if result_list else None

    except requests.exceptions.RequestException as e:
        print(f"❌ 请求失败: {str(e)}")
        return None
    except Exception as e:
        print(f"❌ 数据处理失败: {str(e)}")
        return None


def post_risk_assessment(content_text, progress_text, next_plan_text):
    """调用风险评估接口，传入拼接后的三个字段文本"""
    url = "https://csm-boe.bytedance.net/api/follow?Action=QueryRiskAssessment"
    headers = {
        "Content-Type": "application/json",
        "Origin": "https://csm-boe.bytedance.net",
        "x-date": "2025-06-10T14:36:39.383Z",
        "x-tt-env": "boe_self_testing_i08z7d",
        "Accept": "application/json",
        "Referer": "https://csm-boe.bytedance.net/",
        # 请替换为有效Cookie
        "Cookie": "people-lang=zh; aigc_user_id=2000121572; x-lang=zh-CN; X-EPS-AUTH-TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJVc2VySW5mbyI6eyJOYW1lIjoi546L5aWH6ZO2IiwiRW5OYW1lIjoiUWl5aW4gV2FuZyIsIkF2YXRhclVybCI6Imh0dHBzOi8vczMtaW1maWxlLmZlaXNodWNkbi5jb20vc3RhdGljLXJlc291cmNlL3YxL3YzXzAwbG9fZDRkZGUxZGQtMjk1Yy00NTk2LTlhOTItZjJlNmZjYWNjMmJnfj9pbWFnZV9zaXplPTcyeDcyXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9aW1hZ2VcdTAwMjZzdGlja2VyX2Zvcm1hdD0ud2VicCIsIkVtYWlsIjoid2FuZ3FpeWluQGJ5dGVkYW5jZS5jb20iLCJFbXBsb3llZU51bWJlciI6IjU4MTk2ODAiLCJMYXJrVXNlcklkIjoiYmMxNzVkOTMiLCJSZWZyZXNoVG9rZW4iOiIiLCJPcmlnaW5Vc2VySW5mbyI6bnVsbH0sImlzcyI6ImVwc19hdXRoIiwiZXhwIjoxNzU0NTM3OTcwLCJpYXQiOjE3NTE5NDU5NzB9.WZbePYSoo0X1MdiRvBpYZUbibb9ZuEPrnjUWh-24VNo; titan_passport_id=cn/bytedance/a8508fcd-cfaf-40e6-a6dd-949bf75457a4|ce/bytedance/cc198801-281f-4d33-ba11-396f119c913d; X-Risk-Browser-Id=cf50a14d227b36154f94927983655ef214d46c296c0c58a7d3438d1c3fb7f166; bd_sso_3b6da9=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTI3NDE1OTEsImlhdCI6MTc1MjEzNjc5MSwiaXNzIjoic3NvLmJ5dGVkYW5jZS5jb20iLCJzdWIiOiJjZDFreTRnbDZxbWt3bGd2N3dtaCIsInRlbmFudF9pZCI6ImhncTN0Y2NwM2kxc2pqbjU4emlrIn0.sw13evl5a3XUUodUqiNb6_hHOOgLCDrxWixTDhBjpSErwih8tQ627l_CPx3yy7AYqSJiOsEz4a-gQZv_JKSYY3tPZ3ye2697oToO_9KauhFBaAah_NSFb8zytZ3UzUI7YGr4gnjxaAxXb6FwbOCB5sWUDOrhJya35_j-lfVKLp7bpsreh8Y4Jow-1oQrPYMfQZFRbbdRmXnHjXBdxKWk2-VhBHeS_gHd57QFjV0sPPkQE5I-gKBv9vGTRA_i55jxgL29ETyU85LsQuCPZubV2NFn3A6LLY86FyvSkdQ2hwYWjLMOUCnFixcIl6Qw9FoESRt5uFDbOg9HMNNDp8NwNg"
    }
    reformatted(headers)
    payload = {
        "ContentNoteletChildren": content_text,
        "KeyProgress": progress_text,
        "NextPlan": next_plan_text  # 新增：传入NextPlan字段
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=15)
        if response.status_code == 200:
            print(f"✅ 请求成功 (content长度: {len(content_text)}, progress长度: {len(progress_text)}, next_plan长度: {len(next_plan_text)})")
            return response.json()
        else:
            print(f"❌ 请求失败 (状态码: {response.status_code})")
            print("原始响应内容：", response.text[:200] + "...")
            return None
    except Exception as e:
        print(f"❌ 风险评估请求异常: {str(e)}")
        return None


if __name__ == "__main__":
    # 1. 从第一个接口获取数据（包含新增的next_plan_text）
    data_list = fetch_and_extract_data()
    if not data_list:
        print("没有可用的数据")
        exit()

    print(f"共获取到 {len(data_list)} 条有效数据，开始调用风险评估接口...")

    # 2. 调用第二个接口并保存结果（包含next_plan_text）
    results = []
    for idx, data in enumerate(data_list, 1):
        print(f"\n=== 请求 {idx}/{len(data_list)} ===")
        content_text = data["content_notelet_text"]
        progress_text = data["key_progress_text"]
        next_plan_text = data["next_plan_text"]  # 新增：获取next_plan_text

        # 当任一字段有内容时调用接口
        if content_text or progress_text or next_plan_text:
            result = post_risk_assessment(content_text, progress_text, next_plan_text)  # 传入第三个参数
            if result:
                results.append({
                    "request_payload": {
                        "ContentNoteletChildren": content_text,
                        "KeyProgress": progress_text,
                        "NextPlan": next_plan_text  # 新增：保存请求中的NextPlan
                    },
                    "response": result
                })
        else:
            print(f"🚫 跳过空数据 (索引: {idx})")

    # 3. 保存结果到文件（包含NextPlan相关内容）
    with open("risk_assessment_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 完成所有请求，成功 {len(results)} 条")
    print("结果已保存到 risk_assessment_results.json")