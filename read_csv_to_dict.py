#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
读取example.csv文件内容，将客户编号和客户名称列存入字典
"""

import csv


def read_csv_to_dict(csv_file_path):
    """
    读取CSV文件，将客户编号作为键，客户名称作为值存入字典
    
    参数:
        csv_file_path (str): CSV文件路径
    
    返回:
        dict: 包含客户信息的字典，格式为 {客户编号: 客户名称}
    """
    # 创建空字典用于存储客户信息
    customer_dict = {}
    
    try:
        # 打开CSV文件
        with open(csv_file_path, 'r', encoding='utf-8') as file:
            # 创建CSV读取器
            csv_reader = csv.DictReader(file)
            
            # 遍历CSV文件中的每一行
            for row in csv_reader:
                # 获取客户名称和客户编号
                customer_name = row['客户名称']
                customer_id = row['客户编号']
                
                # 将客户信息添加到字典中（客户编号作为键，客户名称作为值）
                customer_dict[customer_id] = customer_name
        
        print(f"成功读取 {csv_file_path} 文件")
        print(f"共读取到 {len(customer_dict)} 条客户记录")
        return customer_dict
        
    except FileNotFoundError:
        print(f"错误: 文件 {csv_file_path} 不存在")
        return {}
    except KeyError as e:
        print(f"错误: CSV文件中缺少列 {e}")
        return {}
    except Exception as e:
        print(f"错误: {e}")
        return {}


def read_csv_to_dict_v2(csv_file_path):
    """
    读取CSV文件的另一种实现方式，使用csv.reader
    
    参数:
        csv_file_path (str): CSV文件路径
    
    返回:
        dict: 包含客户信息的字典，格式为 {客户编号: 客户名称}
    """
    # 创建空字典用于存储客户信息
    customer_dict = {}
    
    try:
        # 打开CSV文件
        with open(csv_file_path, 'r', encoding='utf-8') as file:
            # 创建CSV读取器
            csv_reader = csv.reader(file)
            
            # 跳过表头
            next(csv_reader)
            
            # 遍历CSV文件中的每一行,每一行是一个列表
            for row in csv_reader:
                # 获取客户名称和客户编号
                customer_name = row[0]  # 第一列是客户名称
                customer_id = row[1]     # 第二列是客户编号
                
                # 将客户信息添加到字典中（客户编号作为键，客户名称作为值）
                customer_dict[customer_id] = customer_name
        
        print(f"成功读取 {csv_file_path} 文件")
        print(f"共读取到 {len(customer_dict)} 条客户记录")
        return customer_dict
        
    except FileNotFoundError:
        print(f"错误: 文件 {csv_file_path} 不存在")
        return {}
    except IndexError:
        print("错误: CSV文件格式不正确，缺少必要的列")
        return {}
    except Exception as e:
        print(f"错误: {e}")
        return {}


if __name__ == "__main__":
    # CSV文件路径
    csv_file = "example.csv"
    
    print("===== 方法1: 使用csv.DictReader =====")
    # 使用方法1读取CSV文件
    customer_info = read_csv_to_dict(csv_file)
    
    # 打印结果
    print("\n客户信息字典:")
    for customer_id, customer_name in customer_info.items():
        print(f"{customer_id}: {customer_name}")
    
    print("\n===== 方法2: 使用csv.reader =====")
    # 使用方法2读取CSV文件
    customer_info_v2 = read_csv_to_dict_v2(csv_file)
    
    # 打印结果
    print("\n客户信息字典:")
    for customer_id, customer_name in customer_info_v2.items():
        print(f"{customer_id}: {customer_name}")
