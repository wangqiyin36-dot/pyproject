import json
import requests
import time
def reformatted(headers):#格式化时间为当前时间
    """更新headers中的时间戳"""
    current_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
    current_date = time.strftime("%Y-%m-%d")
    print("current_time", current_time)
    headers["x-date"] = current_time

def post_risk_assessment(content_text, progress_text):
    """调用风险评估接口，传入拼接后的文本"""
    url = "https://csm-boe.bytedance.net/api/follow?Action=QueryRiskAssessment"
    headers = {
        "Content-Type": "application/json",
        "Origin": "https://csm-boe.bytedance.net",
        "x-date": "2025-06-11T10:52:07.373Z",
        "x-tt-env": "boe_self_testing_i08z7d",
        "Accept": "application/json",
        "Referer": "https://csm-boe.bytedance.net/",
        # 请替换为有效Cookie
        "Cookie": "people-lang=zh; X-EPS-AUTH-TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJVc2VySW5mbyI6eyJOYW1lIjoi546L5aWH6ZO2IiwiRW5OYW1lIjoiUWl5aW4gV2FuZyIsIkF2YXRhclVybCI6Imh0dHBzOi8vczEtaW1maWxlLmZlaXNodWNkbi5jb20vc3RhdGljLXJlc291cmNlL3YxL3YzXzAwbG9fZDRkZGUxZGQtMjk1Yy00NTk2LTlhOTItZjJlNmZjYWNjMmJnfj9pbWFnZV9zaXplPTcyeDcyXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9aW1hZ2VcdTAwMjZzdGlja2VyX2Zvcm1hdD0ud2VicCIsIkVtYWlsIjoid2FuZ3FpeWluQGJ5dGVkYW5jZS5jb20iLCJFbXBsb3llZU51bWJlciI6IjU4MTk2ODAiLCJMYXJrVXNlcklkIjoiYmMxNzVkOTMiLCJSZWZyZXNoVG9rZW4iOiIiLCJPcmlnaW5Vc2VySW5mbyI6bnVsbH0sImlzcyI6ImVwc19hdXRoIiwiZXhwIjoxNzUwOTI5MDE5LCJpYXQiOjE3NDgzMzcwMTl9.Xg7dkriFg0aEPKnDei_J5JMdb6UKInp1sQEJH_5IjGk; titan_passport_id=cn/bytedance/314e6479-614b-4954-a8c0-85fd3769447c; bd_sso_3b6da9=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDk3OTcyMjUsImlhdCI6MTc0OTE5MjQyNSwiaXNzIjoic3NvLmJ5dGVkYW5jZS5jb20iLCJzdWIiOiJjZDFreTRnbDZxbWt3bGd2N3dtaCIsInRlbmFudF9pZCI6ImhncTN0Y2NwM2kxc2pqbjU4emlrIn0.qCHE3pAk_KnhfxrJMJwwI1BpnKkzgkxrzhGqBcUduI0BEbMbmtuo5fLVpbQkrdmeg_kFP1kbGlZKVUXsavCI7WKa-dP75OrmRODXq77LmZVeNxCyoj9USVV0dVtsE4qRgimFCpIBH4bXLGGhpX8EjtBz_-NFLE9D8NSbN1wdhy8CW7D3dGwpPV4vh5J6PNQroV4YHebabXUpVoD2UpbSbHNzr4vtBYOMEpZSRHkC8TenfMbEfA0BEHVGGuiHeBSIqzkDClIcBO7pzaiW_VikhcMcbtntS_c1S17wc8S8-hq5gDPCQ7Q6miy5jLaxQEqRIRMR63J-cpGlQiZCyNFADA; gd_random=eyJtYXRjaCI6dHJ1ZSwicGVyY2VudCI6MC40MzQzMjMwNTUzOTUyNTA1fQ==.GvhHSNa1P//GU2Ez51hdxpeB0UuwCFIrt5oiDXu+7f4="
    }
    reformatted(headers)#格式化时间为当前时间

    payload = {
        "ContentNoteletChildren": content_text,
        "KeyProgress": progress_text

    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        if response.status_code == 200:
            print(f"✅ 请求成功 (content长度: {len(content_text)}, progress长度: {len(progress_text)})")
            return response.json()
        else:
            print(f"❌ 请求失败 (状态码: {response.status_code})")
            print("原始响应内容：", response.text[:200] + "...")  # 显示部分响应
            return None
    except Exception as e:
        print(f"❌ 风险评估请求异常: {str(e)}")
        return None


def read_data_from_file(file_path):
    """从文件读取请求数据"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(f"✅ 成功从 {file_path} 读取数据，共 {len(data)} 条记录")
            return data
    except FileNotFoundError:
        print(f"❌ 错误：找不到文件 {file_path}")
        return []
    except json.JSONDecodeError:
        print(f"❌ 错误：文件 {file_path} 不是有效的JSON格式")
        return []
    except Exception as e:
        print(f"❌ 读取文件时发生未知错误: {str(e)}")
        return []


if __name__ == "__main__":
    # 1. 从文件读取数据
    input_file = "risk_assessment_in.json"  # 输入文件路径
    data_list = read_data_from_file(input_file)

    if not data_list:
        print("没有可用的数据，程序退出")
        exit()

    print(f"共获取到 {len(data_list)} 条有效数据，开始调用风险评估接口...")

    # 2. 调用接口并保存结果
    results = []
    for idx, item in enumerate(data_list, 1):
        try:
            # 从请求载荷中提取ContentNoteletChildren和KeyProgress
            request_payload = item.get("request_payload", {})
            content_text = request_payload.get("ContentNoteletChildren", "")
            progress_text = request_payload.get("KeyProgress", "")

            print(f"\n=== 请求 {idx}/{len(data_list)} ===")
            print(f"ContentNoteletChildren长度: {len(content_text)}")
            print(f"KeyProgress长度: {len(progress_text)}")

            if not content_text or not progress_text:
                print(f"🚫 跳过空数据 (索引: {idx})")
                continue

            result = post_risk_assessment(content_text, progress_text)
            if result:
                results.append({
                    "request_payload": {
                        "ContentNoteletChildren": content_text[:100],  # 保存前100字符
                        "KeyProgress": progress_text[:100]
                    },
                    "response": result
                })
        except Exception as e:
            print(f"❌ 处理第 {idx} 条数据时发生错误: {str(e)}")

    # 3. 保存结果到文件
    output_file = "risk_assessment_results_second.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 完成所有请求，成功 {len(results)} 条，失败 {len(data_list) - len(results)} 条")
    print(f"结果已保存到 {output_file}")
