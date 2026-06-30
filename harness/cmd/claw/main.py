#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
程序入口文件
主程序启动点
"""

import sys
import os
import logging

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from harness.internal.engine import AgentEngine
from harness.internal.provider import ClaudeProvider
from harness.internal.tools import Registry, BashTool
from harness.internal.context import Manager


def main():
    """
    主函数
    启动主程序循环
    """
    print("🚀 欢迎来到 go-tiny-claw 引擎启动序列")
    
    # TODO: 1. 初始化模型 Provider (大脑)
    # provider = ClaudeProvider(...)
    
    # TODO: 2. 初始化 Tool Registry (手脚)
    # registry = Registry()
    # registry.register(BashTool())
    
    # TODO: 3. 初始化上下文管理器 (内存管理器)
    # ctx_manager = Manager(...)
    
    # TODO: 4. 组装并启动核心 Engine (操作系统心脏)
    # engine = AgentEngine(provider, registry, ctx_manager)
    
    # print("开始执行任务...")
    # try:
    #     engine.run("帮我检查一下当前目录下的文件并输出一个 README.md 大纲")
    # except Exception as e:
    #     logging.fatal(f"引擎运行崩溃: {e}")
    #     sys.exit(1)
    
    logging.info("架构蓝图搭建完毕，等待各核心模块注入！")


if __name__ == "__main__":
    # 配置日志
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    
    main()
