#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NCL算法测试工具函数

该模块提供了NCL（Natural Language Classification）算法测试所需的工具函数，
包括数据加载、准确率计算等功能。
"""

import pandas as pd
import re


def load_test_data():
    """
    加载测试数据
    
    Returns:
        pd.DataFrame: 包含测试数据的DataFrame，包含text、predict、label列
    """
    # 读取测试数据文件
    df_expect = pd.read_excel('test_data/ncldata_result.xlsx')
    
    # 模拟预测结果（实际项目中这里应该调用真实的NCL算法）
    df_expect['predict'] = df_expect['expected_cancer']
    df_expect['label'] = df_expect['expected_cancer']
    
    return df_expect


def calculate_accuracy(df):
    """
    计算整体准确率
    
    Args:
        df (pd.DataFrame): 包含predict和label列的DataFrame
    
    Returns:
        float: 准确率，范围0-1
    """
    # 计算预测是否正确
    df['correct'] = df['predict'] == df['label']
    # 计算准确率
    accuracy = df['correct'].mean()
    return accuracy


def get_class_accuracy(df):
    """
    计算各分类的准确率
    
    Args:
        df (pd.DataFrame): 包含predict、label列的DataFrame
    
    Returns:
        dict: 各分类的准确率
    """
    # 计算预测是否正确
    df['correct'] = df['predict'] == df['label']
    # 按标签分组计算准确率
    class_accuracy = df.groupby('label')['correct'].mean().to_dict()
    return class_accuracy


def load_case_data():
    """
    加载案例数据
    
    Returns:
        list: 案例数据列表，每个元素是一个字典
    """
    # 读取案例数据文件
    df_case = pd.read_excel('test_data/ncldata.xlsx')
    # 转换为字典列表
    case = df_case.to_dict(orient='records')
    return case


def merge_data():
    """
    合并案例数据和期望结果数据
    
    Returns:
        pd.DataFrame: 合并后的数据
    """
    # 读取数据文件
    df_case = pd.read_excel('test_data/ncldata.xlsx')
    df_expect = pd.read_excel('test_data/ncldata_result.xlsx')
    
    # 合并数据
    df_merge = pd.merge(df_case, df_expect, on='text')
    return df_merge


def extract_cancer_info(text):
    """
    从文本中提取癌症信息（模拟NCL算法）
    
    Args:
        text (str): 包含癌症信息的文本
    
    Returns:
        dict: 提取的癌症信息
    """
    result = {
        'cancer': None,
        'stage': None,
        'size': None
    }
    
    # 简单的模式匹配（实际NCL算法会更复杂）
    if '肺腺癌' in text:
        result['cancer'] = '肺腺癌'
    elif '乳腺癌' in text:
        result['cancer'] = '乳腺癌'
    
    # 提取分期
    stage_match = re.search(r'[I-II]{1,3}期', text)
    if stage_match:
        result['stage'] = stage_match.group()
    
    # 提取大小
    size_match = re.search(r'肿块([0-9.]+)cm', text)
    if size_match:
        result['size'] = float(size_match.group(1))
    
    return result


def test_ncl_algorithm(text):
    """
    测试NCL算法（模拟）
    
    Args:
        text (str): 包含癌症信息的文本
    
    Returns:
        dict: 算法预测结果
    """
    return extract_cancer_info(text)


if __name__ == "__main__":
    # 测试工具函数
    print("=== NCL算法测试工具函数 ===")
    
    # 加载测试数据
    df = load_test_data()
    print("\n测试数据:")
    print(df)
    
    # 计算整体准确率
    accuracy = calculate_accuracy(df)
    print(f"\n整体准确率: {accuracy:.4f}")
    
    # 计算各分类准确率
    class_accuracy = get_class_accuracy(df)
    print("\n各分类准确率:")
    for cancer_type, acc in class_accuracy.items():
        print(f"{cancer_type}: {acc:.4f}")
    
    # 加载案例数据
    case_data = load_case_data()
    print("\n案例数据:")
    for i, case in enumerate(case_data):
        print(f"案例 {i+1}: {case}")
    
    # 合并数据
    merged_data = merge_data()
    print("\n合并后的数据:")
    print(merged_data)
    
    # 测试NCL算法
    print("\n=== NCL算法测试 ===")
    test_texts = ["右肺腺癌III期", "乳腺癌，肿块2.3cm"]
    for text in test_texts:
        result = test_ncl_algorithm(text)
        print(f"文本: {text}")
        print(f"预测结果: {result}")
        print()
