# -*- coding: utf-8 -*-
"""
客户管理模块测试

此模块包含客户相关API接口的测试用例，主要测试客户列表查询功能。
测试使用pytest框架，通过参数化方式执行多个测试场景，并使用API客户端发送请求。
"""

import pytest
import sys
import os

# 添加项目根目录到系统路径，确保可以正确导入utils模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import load_json_file


# 加载测试数据，使用公共的load_json_file工具函数
# 指定正确的文件路径，指向项目根目录下的customer_data.json
'''
- 1.
. (当前目录) ：表示当前所在的目录
- 2.
.. (父级目录) ：表示当前目录的上一级目录
- 3.
../customer_data.json ：表示从当前目录向上一级目录查找名为 "customer_data.json" 的文件
'''
login_data = load_json_file('../customer_data.json')

'''
- 1.
装饰器会遍历 login_data 列表中的每一个元素
- 2.
对列表中的每个元素，都会单独调用一次 test_customer 函数
3.
   将当前测试数据作为 case 参数传递给测试函数
 4.
   pytest 会自动为每个测试用例生成独立的测试结果报告
   - 第一个参数 ：字符串 "case" ，定义测试函数接收的参数名
- 第二个参数 ： login_data ，参数化数据源（列表/元组）
- 功能 ：遍历 login_data 中的每个元素，为每个元素生成一个独立的测试用例
'''
@pytest.mark.parametrize("case", login_data)
def test_customer(case, api_client):
    """
    测试客户列表接口
    
    使用参数化方式，对多个测试场景进行客户列表接口的功能验证。
    测试过程包括发送请求、验证响应状态码、检查响应数据结构和验证预期结果。
    
    参数:
        case (dict): 单个测试用例数据，包含input(输入参数)和expected(期望的客户编号)
        api_client (APIClient): API客户端实例，由conftest.py中的fixture提供
    """
    # 使用conftest.py中定义的api_client fixture
    # 该fixture已经包含了token认证信息，无需额外设置cookie
    
    # 输出测试用例的输入数据，便于调试和日志追踪
    print(f"执行测试用例，输入数据: {case['input']}")
    
    # 发送POST请求到客户接口
    response = api_client.post(
        "/customer",                   # API路径，将与base_url拼接
        json=case["input"],            # 请求体，JSON格式的输入参数
        params={"Action": "ListCustomer"}  # URL查询参数，指定操作为列表查询
        # 不再需要传递cookies参数，因为token已经在api_client fixture中设置
    )
    
    # 记录响应状态和内容，方便调试
    print(f"响应状态码: {response.status_code}")
    response_data = response.json()  # 解析响应体为JSON对象
    print(f"响应内容: {response_data}")
    
    # 验证响应状态码是否为200（表示请求成功）
    assert response.status_code == 200, f"期望状态码200，但得到{response.status_code}"
    
    # 验证响应数据结构的完整性
    assert "Result" in response_data, "响应中缺少Result字段"               # 确保存在Result字段
    assert "List" in response_data["Result"], "响应Result中缺少List字段"  # 确保Result中存在List字段
    assert len(response_data["Result"]["List"]) > 0, "客户列表为空"       # 确保客户列表非空
    
    # 验证第一个客户的编号是否符合预期
    assert response_data["Result"]["List"][0]["CustomerNumber"] == case["expected"], \
        f"期望客户编号{case['expected']}，但得到{response_data['Result']['List'][0]['CustomerNumber']}"
    
    # 输出测试通过信息
    print(f"测试用例通过: 客户编号匹配 {case['expected']}")
   