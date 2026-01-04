# 导入所需模块
import time  # 用于处理时间相关操作
import json  # 用于JSON数据的序列化和反序列化
import datetime  # 用于更复杂的日期时间处理

# 定义params变量，避免使用未定义的变量
# 初始化请求参数字典，包含header和body两部分
params = {
    "header": {
        "x-date": ""  # 初始化x-date字段为空字符串
    },
    "body": "{\"Quarter\": [\"\"]}"  # 默认的空JSON字符串作为body初始值
}

# 获取当前时间和日期信息
# 格式化为ISO 8601格式的时间字符串
current_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")
# 格式化为YYYY-MM-DD格式的日期字符串
current_date = time.strftime("%Y-%m-%d")
# 格式化为YYYY-MM格式的年月字符串
current_day = time.strftime("%Y-%m")

# 打印当前时间，用于调试
print("current_time", current_time)
# 更新header中的x-date字段为当前时间
params["header"]["x-date"] = current_time

# 计算上一个季度的逻辑
# 获取当前日期时间对象
now = datetime.datetime.now()
# 提取当前年份
year = now.year
# 提取当前月份
month = now.month
# 计算当前季度 (1-12月转换为1-4季度)
quarter = (month - 1) // 3 + 1
# 计算上一季度
last_quarter = quarter - 1

# 处理特殊情况：如果当前是第一季度(Q1)，则上一季度应为前一年的第四季度(Q4)
if last_quarter == 0:
    last_quarter = 4  # 设置为第四季度
    year -= 1  # 年份减1，变为前一年
    
# 格式化季度标识，例如"2024_Q3"
result = f"{year}_Q{last_quarter}"
# 打印计算得到的上一季度标识
print("上一季度:", result)

# 尝试解析并更新body中的Quarter字段
try:
    # 将JSON字符串解析为Python字典对象
    bodyJson = json.loads(params["body"])
    
    # 检查必要的数据结构是否存在且格式正确
    # 1. 确保"Quarter"键存在
    # 2. 确保"Quarter"的值是列表类型
    # 3. 确保列表不为空
    if "Quarter" in bodyJson and isinstance(bodyJson["Quarter"], list) and len(bodyJson["Quarter"]) > 0:
        # 更新列表中的第一个元素为计算得到的季度标识
        bodyJson["Quarter"][0] = result
        # 将更新后的字典对象转换回JSON字符串
        params["body"] = json.dumps(bodyJson)
        # 打印更新成功的信息和更新后的body内容
        print("Body更新成功:", params["body"])
    else:
        # 如果数据结构不满足要求，打印错误信息
        print("Body中缺少Quarter列表或列表为空")
        
# 捕获JSON解析错误
except json.JSONDecodeError:
    print("body不是有效的JSON格式")
    
# 捕获其他可能出现的异常
except Exception as e:
    print(f"处理过程中出现错误: {e}")

# 打印最终的params内容，用于验证
print("\n最终参数:")
print(f"Header: {params['header']}")
print(f"Body: {params['body']}")





