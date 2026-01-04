import requests
def fetch_and_sum_counts():
    url = 'https://tesla-x.bytedance.net/tesla/api/caseLibrary/341/folder/8183?branch=master'
    headers = {
        'accept': 'application/json',
        'accept-language': 'zh-CN,zh;q=0.9',
        "referer":'https://tesla-x.bytedance.net/space/276/case/admin/tesla/list?',
        'platform':'teslax',
        'cookie':'capsule=MTc1NjcxNDc4NHxNV0tGUkZLOXJRTXFOekt1cFVGMWxtZmVYV1N6MG1TeUZZSl9oa2VCbHdWcGJ1WGtnbk5TRXJJajA5QkN4U2luTkk2VnBhTkhYQzhfMGxUR2NJcFY4WnVGTEVzR0ZaeFZURlFmSmsxZ1Y4SUw0NTNfZjdKQjh2N3RrUWdVWWNudDBkd3JUOFlvZHdNbGtZVlZlbGFYdWtLRWk3azZmV3dnR1VaMUZ4T092YzFZQXZ4aFVReEZiVWtNOGxkaEh3amJlQ1RBU2hsTVhybVFfVk9OTW1HNFB6YmtLYUJ0RzVoU3BSVnhhYy0wckpueWRWZnFvaThVX213a0FUZEd3ZVA2VEZNazRCOTBjWFRPRllVYlRBRDlsTHZTRzZNM2h2NWk0UHRIOWx1ODhQUXJkWXB6a0tmRVR2ODJ6U1YxSUhlemhkRGJiRmxVZlZQczZ4aXBCcWlmQkpjUkdUOURBVG1aN0tUTE04M3hjaHlmLUZiQ2RrM1owMjBGTkZ2QUNyRVhweThRc0xTMV9iVTR6WHZhNGxQN1Q4bWdvd29lU2tzVC1td3ZwWXc0dTNFNXdlRHN4aG95YkZQZ0ZJeXc1OV9uWVpSaG1Ec2JMRUxkMHNkNjIyT1dVRFUzdWczV1hySVBlXzFUN1MtX1NiaXhoN3U5TVU0cERXWE9PRXhZV19fTGRaZnIxZURzTlRtbXRFdDRuanpJUXVtWTVsWHBkR0ZpVDVSckkzZjBvVmQzcGJ6ejBOdVZpNS00S2F6dVF3UUp0TElWOXJsUmZqVW00WWhmQ0hBaUxQblJ0cWJVNUV5Z3doQjJPcm1lTUFTcXVCbkVYUWllM0RNUTlKZnZueFFLTHdtYWVRWDNabUJxNVNRSWlPc01WcXFBb0JCenlmVjFQNEdCaFpvd1k2M0FHNWh0LVVOVTd5RDI4bG9UN0Vsa2h6VFM1clJMc2NQaDgxUVdUVVFNY2JkMjFXblJzeXpKc1pEeEI5VEhDZmN1N2o2dzhlRjZBZlV1Wi1odFRZQm1TZjQ9fGhRAUXc49uZpKshmnX6sgJAynErfzOC3cR3ulLCo8V-; people-lang=zh; x-lang=zh-CN; X-Risk-Browser-Id=cf50a14d227b36154f94927983655ef214d46c296c0c58a7d3438d1c3fb7f166; i18next=zh-CN; X-EPS-AUTH-TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJVc2VySW5mbyI6eyJOYW1lIjoi546L5aWH6ZO2IiwiRW5OYW1lIjoiUWl5aW4gV2FuZyIsIkF2YXRhclVybCI6Imh0dHBzOi8vczEtaW1maWxlLmZlaXNodWNkbi5jb20vc3RhdGljLXJlc291cmNlL3YxL3YzXzAwbG9fZDRkZGUxZGQtMjk1Yy00NTk2LTlhOTItZjJlNmZjYWNjMmJnfj9pbWFnZV9zaXplPTcyeDcyXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9aW1hZ2VcdTAwMjZzdGlja2VyX2Zvcm1hdD0ud2VicCIsIkVtYWlsIjoid2FuZ3FpeWluQGJ5dGVkYW5jZS5jb20iLCJFbXBsb3llZU51bWJlciI6IjU4MTk2ODAiLCJMYXJrVXNlcklkIjoiYmMxNzVkOTMiLCJSZWZyZXNoVG9rZW4iOiIiLCJPcmlnaW5Vc2VySW5mbyI6bnVsbH0sImlzcyI6ImVwc19hdXRoIiwiZXhwIjoxNzU4NjgzNTkzLCJpYXQiOjE3NTYwOTE1OTN9.3aQpEnMvTqvR4i9C7oaCMQQSG5SVREGMb36zK75nPy4; titan_passport_id=cn/bytedance/2e45d65d-e3cf-473e-af12-c0b0a6824386; bd_sso_3b6da9=eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NTcwMzg4NTQsImlhdCI6MTc1NjQzNDA1NCwiaXNzIjoic3NvLmJ5dGVkYW5jZS5jb20iLCJzdWIiOiJjZDFreTRnbDZxbWt3bGd2N3dtaCIsInRlbmFudF9pZCI6ImhncTN0Y2NwM2kxc2pqbjU4emlrIn0.R0eS4q13euKhutQuEnrcDY04qP_cWNH9oCRj8bv40ReQESwN_y4NdHjiigg4M7pfDWmt0ZEtUoMBAmsHnZcCsrMp6JXULvzS_k1s8Tguar4b9MOt2M0YPKNErj0bbFxApjnAoCR8rTOlxHKUFg7aOoXChSyp4WrMegFjKta9q90PbI1nUB99ZbkGMVpCShvtQ1J4X74Qd1iRdZkRw13HIcYLT3tPuCM4rwyMtQaWyw8bLL1-6e7R1DS1i4XKcQ6YO83ZQ7lVrBAFOD5k4BupGc5TezjvIDT2Njn17-0CiuNHyFexAOnYD-u9W3xdNIR_r8JxHOfCVdwLI2EHnUn6LQ; lgw_csrf_token=a6667d95e843d77c8db1ac992ad81092cf6240fb-1756709051; gd_random=eyJtYXRjaCI6dHJ1ZSwicGVyY2VudCI6MC42ODU2MTk2NDk5Mzc2MDk5fQ==.2Ys2p4+Xi2149qZPYxNHxUWTyysl3wrgj/ss/ylVjbc=',
      'x-jwt-token': 'eyJhbGciOiJSUzI1NiIsImtpZCI6IiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJwYWFzLnBhc3Nwb3J0LmF1dGgiLCJleHAiOjE3NTY3ODI5MTUsImlhdCI6MTc1Njc3OTI1NSwidXNlcm5hbWUiOiJ3YW5ncWl5aW4iLCJ0eXBlIjoicGVyc29uX2FjY291bnQiLCJyZWdpb24iOiJjbiIsInRydXN0ZWQiOnRydWUsInV1aWQiOiIwODQ2OWZkYy1jMzE1LTQ5YTUtOWEzMC1mMzM4NDQ5MmE2YWIiLCJzaXRlIjoib25saW5lIiwiYnl0ZWNsb3VkX3RlbmFudF9pZCI6ImJ5dGVkYW5jZSIsImJ5dGVjbG91ZF90ZW5hbnRfaWRfb3JnIjoiYnl0ZWRhbmNlIiwic2NvcGUiOiJieXRlZGFuY2UiLCJzZXF1ZW5jZSI6IkNsaWVudCBTZXJ2aWNlIiwib3JnYW5pemF0aW9uIjoi5L2T6aqM5LiO5pyN5YqhLeeBq-WxseW8leaTji3lubPlj7DmnI3liqHmlK_mjIEt6LSo6YeP5L-d6ZqcIiwid29ya19jb3VudHJ5IjoiQ0hOIiwibG9jYXRpb24iOiJDTiIsImF2YXRhcl91cmwiOiJodHRwczovL3MxLWltZmlsZS5mZWlzaHVjZG4uY29tL3N0YXRpYy1yZXNvdXJjZS92MS92M18wMGxvX2Q0ZGRlMWRkLTI5NWMtNDU5Ni05YTkyLWYyZTZmY2FjYzJiZ34_aW1hZ2Vfc2l6ZT1ub29wXHUwMDI2Y3V0X3R5cGU9XHUwMDI2cXVhbGl0eT1cdTAwMjZmb3JtYXQ9cG5nXHUwMDI2c3RpY2tlcl9mb3JtYXQ9LndlYnAiLCJlbWFpbCI6IndhbmdxaXlpbkBieXRlZGFuY2UuY29tIiwiZW1wbG95ZWVfaWQiOjU4MTk2ODAsIm5ld19lbXBsb3llZV9pZCI6NTgxOTY4MH0.kds96c7kN7v-v96z5jKFGC4Su1KKUlFzh9z0kFW9qa3uLg6JVJwnFrOgmE99KVHmQ33kk4VW2O7ISLwjELy7O6yn5u8HSGB4NapxN0LApLsf2ONtPHR30B5Y_4SCNv9KetnmY3F7HUmnCyAnAHDFMfjRxOpvj-Bg8nj7SsOC6AQ'
    }
#由于公司内部限制，所以请求头要写全，否则容易出现请求没有权限,cookie和token会过期，要从接口重新粘贴下
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 如果响应码不是 200，会抛出异常

        result = response.json()
        print("👉 接口返回：", result)
        if result.get("code") != 0 or not isinstance(result.get("data"), list):
            raise ValueError("接口返回异常或数据格式不符合预期")

        total_count = sum(item.get("count", 0) for item in result["data"])
        print("✅ 总 count 值:", total_count)
        return total_count

    except requests.RequestException as req_err:
        print("❌ 请求失败:", req_err)
    except ValueError as val_err:
        print("❌ 数据处理出错:", val_err)
    except Exception as e:
        print("❌ 其他错误:", e)


# 调用函数
fetch_and_sum_counts()



