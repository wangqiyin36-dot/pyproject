import requests
import time

#在这个文件中封装请求类
current_time=time.strftime("%Y-%m-%dT%H:%M:%SZ")#ISO 8601格式时间

class api_client:
    def __init__(self,base_url,token=None):
        self.base_url=base_url
        self.token=token
        self.session=requests.Session()
        if token:
            token_parts=token.split('=', 1)
            if len(token_parts) > 1:
                cookie_name = token_parts[0]
                cookie_value = unquote(token_parts[1])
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
            Response: requests库的Response对象，包含服务器响应信息和数据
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
            Response: requests库的Response对象，包含服务器响应信息和数据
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
