# -*- coding: utf-8 -*-
"""
测试工具模块

此模块提供测试过程中常用的工具函数，如数据加载、通用断言等公共功能，
可被多个测试模块共享使用，提高代码复用率和可维护性。
"""

from pathlib import Path
import json
import logging

# 配置日志记录器
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def load_json_file(file_name, base_dir=None):
    """
    通用JSON测试数据加载函数
    
    从指定的JSON文件中加载测试用例数据，支持自定义文件名和基础目录。
    
    参数:
        file_name (str): 要加载的JSON文件名
        base_dir (Path, optional): 基础目录路径，如果不提供则使用调用脚本所在目录
        
    返回:
        list: 测试用例数据列表，每个元素包含input(输入数据)和expected(期望结果)
        如果文件不存在或发生错误，则返回空列表
    """
    try:
        # 如果未提供基础目录，则使用调用脚本所在目录
        if base_dir is None:
            # 获取调用此函数的脚本所在目录
            import inspect
            caller_frame = inspect.currentframe().f_back
            caller_file = caller_frame.f_code.co_filename
            base_dir = Path(caller_file).parent
        
        # 构建测试数据文件的完整路径
        file_path = base_dir / file_name
        
        # 记录调试信息：打印正在尝试打开的文件路径
        logger.info(f"尝试加载测试数据文件: {file_path}")
        
        # 检查文件是否存在
        if not file_path.exists():
            logger.error(f"测试数据文件 {file_path} 不存在")
            return []
        
        # 使用UTF-8编码打开文件并加载JSON数据
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)
            logger.info(f"成功加载测试数据，共 {len(data)} 条测试用例")
            return data
            
    except json.JSONDecodeError as e:
        logger.error(f"解析JSON文件时出错: {e}")
        return []
    except Exception as e:
        logger.error(f"加载JSON文件时发生未知错误: {e}")
        return []


def assert_response_valid(response, expected_status_code=200):
    """
    验证API响应的通用断言函数
    
    参数:
        response: API响应对象
        expected_status_code: 期望的HTTP状态码，默认为200
        
    返回:
        dict: 响应数据的JSON对象
        
    异常:
        AssertionError: 当响应不符合预期时抛出
    """
    # 验证响应状态码
    assert response.status_code == expected_status_code, \
        f"期望状态码 {expected_status_code}，但得到 {response.status_code}"
    
    # 尝试解析响应数据
    try:
        response_data = response.json()
        logger.info(f"响应数据解析成功，状态码: {response.status_code}")
        return response_data
    except Exception as e:
        logger.error(f"解析响应数据失败: {e}")
        raise AssertionError(f"无法解析响应数据: {e}")