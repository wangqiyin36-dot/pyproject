import json
import pandas as pd

# 读取JSON文件
with open('risk_assessment_results.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# 初始化空列表来存储输入和输出数据
inputs = []
outputs = []

# 遍历JSON数据
for item in data:
    request_payload = item['request_payload']
    response = item['response']

    # 拼接ContentNoteletChildren和KeyProgress的值
    input_text = f"{request_payload.get('ContentNoteletChildren', '')} {request_payload.get('KeyProgress', '')}"
    inputs.append(input_text)

    # 获取Result内容
    result = response.get('Result', {})
    outputs.append(result)

# 创建DataFrame
df = pd.DataFrame({
    '输入列': inputs,
    '输出列': outputs
})

# 将DataFrame保存到Excel文件
df.to_excel('output_result.xlsx', index=False)