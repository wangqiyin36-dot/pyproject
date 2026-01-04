# -*- coding: utf-8 -*-
"""
API客户端模块

此模块提供了一个封装了HTTP请求功能的APIClient类，用于与API服务器进行交互。
主要功能包括：
1. 会话管理：维护HTTP会话以复用连接
2. 认证处理：支持通过token进行API认证
3. 请求封装：提供简化的HTTP请求方法
4. 错误处理：自动处理HTTP错误状态码
"""

import requests
from urllib.parse import unquote


class APIClient:
    """
    API客户端类
    
    用于与API服务器进行交互的客户端，封装了HTTP请求的常用功能，
    支持会话管理、认证和请求构建等功能。
    """
    
    def __init__(self, base_url, token=None):
        """
        初始化API客户端
        
        参数:
            base_url (str): API基础URL，所有请求的起点
            token (str, optional): 认证令牌，格式为"Cookie名称=令牌值"。
                                  若提供，将自动设置到会话的cookies中
        """
        # 创建requests会话对象，用于复用连接和管理cookies
        self.session = requests.Session()
        # 保存API基础URL，用于构建完整请求路径
        self.base_url = base_url
        
        # 如果提供了token，则设置到session的cookies中
        if token:
            # 解析token字符串，提取Cookie名称和实际的token值
            token_parts = token.split('=', 1)
            if len(token_parts) > 1:
                # 提取Cookie名称
                cookie_name = token_parts[0]
                # 提取Cookie值并解码URL编码的字符
                cookie_value = unquote(token_parts[1])
                # 将token设置到session的cookies中，以便后续请求自动携带认证信息
                self.session.cookies.set(cookie_name, cookie_value)

    def post(self, path, json=None, params=None, headers=None, cookies=None):
        """
        发送POST请求
        
        参数:
            path (str): API路径，将与base_url拼接形成完整URL
            json (dict, optional): 请求体JSON数据
            params (dict, optional): URL查询参数
            headers (dict, optional): 请求头，将与会话默认头合并
            cookies (dict, optional): 额外的cookies，将与会话cookies合并
            
        返回:
            requests.Response: 请求响应对象
            
        异常:
            requests.HTTPError: 当HTTP状态码表示错误时（4xx或5xx）
        """
        # 构建完整的请求URL，将基础URL和路径拼接
        url = f"{self.base_url}{path}"
        # 发送POST请求
        response = self.session.post(
            url,
            json=json,          # 请求体JSON数据
            params=params,      # URL查询参数
            headers=headers,    # 自定义请求头
            cookies=cookies     # 额外cookies
        )
        # 检查响应状态码，如果不是2xx成功状态码，则抛出异常
        response.raise_for_status()
        # 返回响应对象
        return response
    
    def get(self, path, params=None, headers=None, cookies=None):
        """
        发送GET请求
        
        参数:
            path (str): API路径，将与base_url拼接形成完整URL
            params (dict, optional): URL查询参数
            headers (dict, optional): 请求头，将与会话默认头合并
            cookies (dict, optional): 额外的cookies，将与会话cookies合并
            
        返回:
            requests.Response: 请求响应对象
            
        异常:
            requests.HTTPError: 当HTTP状态码表示错误时（4xx或5xx）
        """
        # 构建完整的请求URL，将基础URL和路径拼接
        url = f"{self.base_url}{path}"
        # 发送GET请求
        response = self.session.get(
            url,
            params=params,      # URL查询参数
            headers=headers,    # 自定义请求头
            cookies=cookies     # 额外cookies
        )
        # 检查响应状态码，如果不是2xx成功状态码，则抛出异常
        response.raise_for_status()
        # 返回响应对象
        return response
        