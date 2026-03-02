#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSV文件写入操作示例
演示如何将数据写入CSV文件，包括基本写入和使用DictWriter写入
"""

import csv


def write_csv_basic(output_file):
    """
    使用csv.writer基本方式写入CSV文件
    
    参数:
        output_file (str): 输出CSV文件路径
    """
    try:
        # 打开CSV文件，使用'w'模式写入，newline=''避免多余空行
        with open(output_file, 'w', newline='', encoding='utf-8') as file:
            # 创建CSV写入器
            csv_writer = csv.writer(file)
            
            # 写入表头
            csv_writer.writerow(['客户名称', '客户编号', '联系电话'])
            
            # 写入数据行
            csv_writer.writerow(['客户1', 'acc001', '13800138001'])
            csv_writer.writerow(['客户2', 'acc002', '13800138002'])
            csv_writer.writerow(['客户3', 'acc003', '13800138003'])
        
        print(f"成功使用基本方式写入 {output_file} 文件")
        
    except Exception as e:
        print(f"错误: {e}")


def write_csv_with_dict(output_file):
    """
    使用csv.DictWriter写入CSV文件
    
    参数:
        output_file (str): 输出CSV文件路径
    """
    try:
        # 定义表头
        fieldnames = ['客户名称', '客户编号', '联系电话']
        
        # 准备数据
        customer_data = [
            {'客户名称': '客户4', '客户编号': 'acc004', '联系电话': '13800138004'},
            {'客户名称': '客户5', '客户编号': 'acc005', '联系电话': '13800138005'},
            {'客户名称': '客户6', '客户编号': 'acc006', '联系电话': '13800138006'}
        ]
        
        # 打开CSV文件
        with open(output_file, 'w', newline='', encoding='utf-8') as file:
            # 创建DictWriter对象，指定表头
            csv_dict_writer = csv.DictWriter(file, fieldnames=fieldnames)
            
            # 写入表头
            csv_dict_writer.writeheader()
            
            # 写入数据
            for customer in customer_data:
                csv_dict_writer.writerow(customer)
        
        print(f"成功使用DictWriter写入 {output_file} 文件")
        
    except Exception as e:
        print(f"错误: {e}")


def write_csv_append(output_file):
    """
    向CSV文件追加数据
    
    参数:
        output_file (str): 输出CSV文件路径
    """
    try:
        # 打开CSV文件，使用'a'模式追加
        with open(output_file, 'a', newline='', encoding='utf-8') as file:
            # 创建CSV写入器
            csv_writer = csv.writer(file)
            
            # 追加数据行
            csv_writer.writerow(['客户7', 'acc007', '13800138007'])
            csv_writer.writerow(['客户8', 'acc008', '13800138008'])
        
        print(f"成功向 {output_file} 文件追加数据")
        
    except Exception as e:
        print(f"错误: {e}")


def write_csv_with_quoting(output_file):
    """
    写入CSV文件时控制引号
    
    参数:
        output_file (str): 输出CSV文件路径
    """
    try:
        # 打开CSV文件
        with open(output_file, 'w', newline='', encoding='utf-8') as file:
            # 创建CSV写入器，指定引号规则
            csv_writer = csv.writer(
                file, 
                quoting=csv.QUOTE_ALL  # 所有字段都加引号
            )
            
            # 写入数据
            csv_writer.writerow(['客户名称', '客户编号', '备注'])
            csv_writer.writerow(['客户9', 'acc009', '备注包含,逗号'])
            csv_writer.writerow(['客户10', 'acc010', '备注包含"引号'])
        
        print(f"成功写入带引号控制的 {output_file} 文件")
        
    except Exception as e:
        print(f"错误: {e}")


def main():
    """
    主函数，演示各种CSV写入操作
    """
    print("CSV文件写入操作示例")
    print("=" * 40)
    
    # 演示基本写入
    write_csv_basic('output_basic.csv')
    print()
    
    # 演示使用DictWriter写入
    write_csv_with_dict('output_dict.csv')
    print()
    
    # 演示追加数据
    write_csv_append('output_basic.csv')
    print()
    
    # 演示引号控制
    write_csv_with_quoting('output_quoting.csv')
    print()
    
    print("所有操作完成！")


if __name__ == "__main__":
    main()