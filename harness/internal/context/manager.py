# -*- coding: utf-8 -*-
"""
Manager - 上下文管理器
内存管理器，负责 Token 监控和 Prompt 动态组装
"""


class Manager:
    """
    上下文管理器
    管理对话上下文、Token 使用和 Prompt 组装
    """
    
    def __init__(self):
        """初始化上下文管理器"""
        self.context = {}
        self.token_count = 0
    
    def add_message(self, role, content):
        """
        添加消息到上下文
        :param role: 角色（user/assistant/system）
        :param content: 消息内容
        """
        self.context.setdefault("messages", []).append({
            "role": role,
            "content": content
        })
        self.token_count += len(content)
    
    def get_context(self):
        """
        获取当前上下文
        :return: 上下文数据
        """
        return self.context
    
    def get_token_count(self):
        """
        获取 Token 计数
        :return: Token 数量
        """
        return self.token_count
