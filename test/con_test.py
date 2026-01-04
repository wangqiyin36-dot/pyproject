from api_client_test import api_client
import pytest
import time
current_date=time.strftime("%Y-%m-%d", time.localtime())
current_date = time.strftime("%Y-%m-%d")  # YYYY-MM-DD格式日期

defaulttoken=default_token_csm
@pytest.fixture(scope="session")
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
    # 创建API客户端实例，配置基础URL和认证令牌（自定义或默认）
    client = api_client(base_url="https://api.eps.bytedance.net", token=token or defaulttoken)
    
    # 设置必要的请求头信息，包括User-Agent、Accept、Content-Type、Date、X-Date
    client.session.headers.update({
        "User-Agent": "python-requests/2.26.0",
        "Accept": "*/*",
        "Content-Type": "application/json",
        "Date": current_time,
        "X-Date": current_date
    })
    
    # 返回配置好的API客户端实例
    return client
    client.session.close()