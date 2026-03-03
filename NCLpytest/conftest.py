#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NCL算法测试配置文件

该文件定义了NCL算法测试所需的fixtures，为测试用例提供数据和配置信息。
"""

import pytest
from utils import load_test_data, load_case_data, merge_data


@pytest.fixture(scope="session")
def test_data():
    """
    提供测试数据的fixture
    
    Returns:
        pd.DataFrame: 包含测试数据的DataFrame
    """
    return load_test_data()


@pytest.fixture(scope="session")
def case_data():
    """
    提供案例数据的fixture
    
    Returns:
        list: 案例数据列表
    """
    return load_case_data()


@pytest.fixture(scope="session")
def merged_data():
    """
    提供合并数据的fixture
    
    Returns:
        pd.DataFrame: 合并后的数据
    """
    return merge_data()


@pytest.fixture(scope="function")
def sample_case(case_data):
    """
    提供单个案例数据的fixture
    
    Args:
        case_data (list): 案例数据列表
    
    Returns:
        dict: 单个案例数据
    """
    # 返回第一个案例作为示例
    if case_data:
        return case_data[0]
    return {}
