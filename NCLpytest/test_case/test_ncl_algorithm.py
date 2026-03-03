#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NCL算法测试用例

该文件包含对NCL（Natural Language Classification）算法的测试用例，
测试算法在医疗文本分类任务上的性能。
"""

import pytest
import pandas as pd
from utils import load_test_data, calculate_accuracy, get_class_accuracy


def test_ncl_algorithm_accuracy():
    """
    测试NCL算法的整体准确率
    """
    # 加载测试数据
    df = load_test_data()
    
    # 计算整体准确率
    accuracy = calculate_accuracy(df)
    
    # 断言准确率大于等于0.8
    assert accuracy >= 0.8, f"算法准确率过低: {accuracy:.4f}"
    print(f"NCL算法整体准确率: {accuracy:.4f}")


def test_ncl_algorithm_class_accuracy():
    """
    测试NCL算法在不同癌症类型上的准确率
    """
    # 加载测试数据
    df = load_test_data()
    
    # 计算各分类的准确率
    class_accuracy = get_class_accuracy(df)
    
    # 打印各分类准确率
    print("各癌症类型准确率:")
    for cancer_type, acc in class_accuracy.items():
        print(f"{cancer_type}: {acc:.4f}")
    
    # 断言所有分类的准确率都大于等于0.7
    for cancer_type, acc in class_accuracy.items():
        assert acc >= 0.7, f"{cancer_type}类型准确率过低: {acc:.4f}"


def test_ncl_algorithm_data_integrity():
    """
    测试数据完整性
    """
    # 加载测试数据
    df = load_test_data()
    
    # 断言数据不为空
    assert not df.empty, "测试数据为空"
    
    # 断言必要的列存在
    required_columns = ['text', 'predict', 'label']
    for column in required_columns:
        assert column in df.columns, f"缺少必要列: {column}"
    
    # 断言没有空值
    assert not df['text'].isnull().any(), "文本列存在空值"
    assert not df['predict'].isnull().any(), "预测列存在空值"
    assert not df['label'].isnull().any(), "标签列存在空值"


if __name__ == "__main__":
    pytest.main([__file__])
