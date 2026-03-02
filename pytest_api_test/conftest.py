# -*- coding: utf-8 -*-
"""
客户管理API测试的配置文件
此文件定义了API测试所需的fixtures，为测试用例提供API客户端会话和必要的配置信息
"""

import pytest
import time
from .api_client import APIClient  # 导入我们修改的APIClient类，支持token认证

# 生成当前时间戳和日期
# 用于请求头中的时间标识，符合API接口要求
current_time = time.strftime("%Y-%m-%dT%H:%M:%SZ")  # ISO 8601格式时间
current_date = time.strftime("%Y-%m-%d")  # YYYY-MM-DD格式日期

# 定义默认的token_csm
# 这是API认证所需的令牌，包含用户信息和权限数据
# 格式为：Cookie名称=令牌值
# 默认令牌已预先配置好，可通过参数覆盖

default_token_csm = "默认token"


@pytest.fixture(scope="session")#- session : 整个测试会话只执行一次
#- 其他可选值: function (默认，每个测试函数), class (每个测试类), module (每个测试模块)
def api_client(token=None):
    """
    创建一个全局的API客户端会话
    
    参数:
        token (str, optional): 自定义的认证令牌，若不提供则使用默认令牌
    
    返回:
        APIClient: 配置好的API客户端实例
    
    功能:
        1. 创建API客户端实例并配置基础URL
        2. 设置认证令牌（自定义或默认）
        3. 配置必要的请求头信息
        4. 在测试结束后关闭会话，释放资源
    """
    # 使用我们修改的APIClient类，传入base_url和token
    # 如果没有提供token参数，则使用默认的token_csm
    client = APIClient(
        base_url="baseurl",  # API接口基础路径
        token=token or default_token_csm  # 使用传入的token或默认token
    )
    
    # 设置请求头
    # 这些请求头是API调用所必需的，确保请求能够被正确处理
    client.session.headers.update({
        "x-date": current_time,  # 时间戳，用于API请求验证
        "content-type": "application/json; charset=utf-8",  # 内容类型，指定为JSON格式
        "Origin": "yuming",  # 来源域名，用于跨域安全验证
        "Accept": "application/json",  # 接受的响应格式
        "Referer": "yuming/"  # 引用页面，用于请求来源验证
    })

    # 使用yield生成器模式，实现测试前后的资源管理
    # yield之前的代码在测试开始前执行
    # yield之后的代码在测试结束后执行
    yield client  # 将配置好的客户端实例传递给测试函数

    # 清理工作
    # 测试结束后关闭会话，释放网络资源
    client.session.close()


@pytest.fixture(scope="class")
def login_data():
    """
    加载登录测试数据
    
    返回:
        list: 包含登录测试用例的列表，每个元素为一个字典，包含username和password键
    """
    return load_json_file("login_data.json")