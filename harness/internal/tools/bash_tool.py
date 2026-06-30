# -*- coding: utf-8 -*-
"""
BashTool - Bash 命令执行工具
基础极简工具，用于执行 shell 命令
"""


class BashTool:
    """
    Bash 命令执行工具
    允许在系统中执行 bash 命令
    """
    
    def execute(self, command):
        """
        执行 bash 命令
        :param command: bash 命令
        :return: 命令执行结果
        """
        import subprocess
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f"命令执行失败: {e}"
