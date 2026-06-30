# -*- coding: utf-8 -*-
"""
Registry - 工具注册表
管理所有可用工具的注册和查找
"""


class Registry:
    """
    工具注册表
    负责注册和管理各种工具
    """
    
    def __init__(self):
        """初始化注册表"""
        self.tools = {}
    
    def register(self, tool):
        """
        注册工具
        :param tool: 工具实例
        """
        tool_name = tool.__class__.__name__
        self.tools[tool_name] = tool
    
    def get_tool(self, tool_name):
        """
        获取工具
        :param tool_name: 工具名称
        :return: 工具实例
        """
        return self.tools.get(tool_name)
