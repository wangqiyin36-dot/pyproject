#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库多参数参数化查询示例

本文件展示了在Python数据库操作中使用多个参数进行参数化查询的不同方法，
包括：元组参数、列表参数、字典命名参数以及批量操作参数化查询。
"""

# 假设我们使用pymysql模块进行MySQL数据库操作
# import pymysql


def example_tuple_params():
    """示例1：使用元组传递多个参数
    
    这是最常用的多参数传递方式，参数按顺序替换SQL语句中的占位符。
    """
    print("\n=== 示例1：使用元组传递多个参数 ===")
    
    # 模拟数据库连接和游标
    # conn = pymysql.connect(host='localhost', user='user', password='password', database='test_db')
    # cursor = conn.cursor(pymysql.cursors.DictCursor)
    
    # 1. 多个参数的查询
    account_number = '123456'
    level = 'VIP'
    
    # SQL语句中使用多个%s占位符
    sql = """
        SELECT id, account_number, first_level, now_level, 
               after_sales_service_time, cooperate_background 
        FROM account_service_info 
        WHERE account_number = %s AND now_level = %s
        ORDER BY id ASC
    """
    
    # 将多个参数放入元组中传递
    params = (account_number, level)
    print(f"SQL语句: {sql}")
    print(f"参数元组: {params}")
    # cursor.execute(sql, params)
    print("执行方式: cursor.execute(sql, params)")
    
    # 2. 使用LIKE子句的多参数查询
    keyword1 = 'tech'
    keyword2 = 'company'
    
    sql_like = """
        SELECT * FROM companies 
        WHERE company_name LIKE %s OR business_description LIKE %s
    """
    
    # 注意：通配符%需要在Python中添加，而不是在SQL语句中
    like_params = (f'%{keyword1}%', f'%{keyword2}%')
    print(f"\n带LIKE的SQL: {sql_like}")
    print(f"LIKE参数: {like_params}")
    # cursor.execute(sql_like, like_params)


def example_list_params():
    """示例2：使用列表传递多个参数
    
    除了元组，也可以使用列表传递参数，功能与元组相同。
    """
    print("\n=== 示例2：使用列表传递多个参数 ===")
    
    # 准备参数
    start_date = '2024-01-01'
    end_date = '2024-12-31'
    min_amount = 1000.0
    
    # SQL语句
    sql = """
        SELECT order_id, order_date, amount, customer_id 
        FROM orders 
        WHERE order_date BETWEEN %s AND %s 
          AND amount > %s
    """
    
    # 使用列表传递参数
    params_list = [start_date, end_date, min_amount]
    print(f"SQL语句: {sql}")
    print(f"参数字典: {params_list}")
    # cursor.execute(sql, params_list)
    print("执行方式: cursor.execute(sql, params_list)")


def example_dict_params():
    """示例3：使用字典传递命名参数
    
    使用命名参数可以提高代码可读性，特别是当参数较多时。
    注意：不同数据库驱动的命名参数语法可能不同。
    """
    print("\n=== 示例3：使用字典传递命名参数 ===")
    
    # 准备参数字典
    params_dict = {
        'account_num': '654321',
        'status_value': 'active',
        'min_score': 80
    }
    
    # MySQL使用:%s作为命名参数（注意：不同数据库语法可能不同）
    sql = """
        SELECT id, account_number, status, score 
        FROM accounts 
        WHERE account_number = %(account_num)s 
          AND status = %(status_value)s 
          AND score >= %(min_score)s
    """
    
    print(f"SQL语句: {sql}")
    print(f"参数字典: {params_dict}")
    # cursor.execute(sql, params_dict)
    print("执行方式: cursor.execute(sql, params_dict)")
    print("注意：命名参数语法可能因数据库驱动而异，MySQL使用:%参数名")


def example_batch_operations():
    """示例4：批量操作参数化查询
    
    executemany()方法用于执行批量操作，可以高效地插入或更新多条记录。
    """
    print("\n=== 示例4：批量操作参数化查询 ===")
    
    # 准备多条记录的参数列表
    # 每个元素是一个元组，代表一条记录的参数
    batch_params = [
        ('customer1', 'John', 'Doe', 'john@example.com'),
        ('customer2', 'Jane', 'Smith', 'jane@example.com'),
        ('customer3', 'Bob', 'Johnson', 'bob@example.com')
    ]
    
    # 插入多条记录的SQL
    insert_sql = """
        INSERT INTO customers (account_number, first_name, last_name, email) 
        VALUES (%s, %s, %s, %s)
    """
    
    print(f"批量插入SQL: {insert_sql}")
    print(f"批量参数:")
    for params in batch_params:
        print(f"  {params}")
    # cursor.executemany(insert_sql, batch_params)
    # conn.commit()  # 别忘了提交事务
    print("执行方式: cursor.executemany(insert_sql, batch_params)")
    print("注意：批量操作后需要提交事务")


def example_conditional_query():
    """示例5：动态条件参数化查询
    
    当查询条件不固定时，可以动态构建SQL和参数。
    """
    print("\n=== 示例5：动态条件参数化查询 ===")
    
    # 假设这些参数可能有也可能没有
    filters = {
        'account_number': '789012',  # 可选参数
        'level': 'Premium',         # 可选参数
        # 'status': 'active'        # 这个参数可能不存在
    }
    
    # 基础SQL
    base_sql = "SELECT * FROM accounts WHERE 1=1"
    params = []
    
    # 动态添加条件
    if 'account_number' in filters:
        base_sql += " AND account_number = %s"
        params.append(filters['account_number'])
    
    if 'level' in filters:
        base_sql += " AND level = %s"
        params.append(filters['level'])
    
    if 'status' in filters:
        base_sql += " AND status = %s"
        params.append(filters['status'])
    
    print(f"动态构建的SQL: {base_sql}")
    print(f"动态参数: {params}")
    
    # 如果有参数就传递，没有就只执行SQL
    # if params:
    #     cursor.execute(base_sql, params)
    # else:
    #     cursor.execute(base_sql)
    
    print("执行方式: 根据参数存在与否选择不同的执行方式")
    print("注意：动态构建SQL时始终使用参数化查询，避免字符串拼接导致的SQL注入")


def main():
    """
    主函数，运行所有示例
    """
    print("数据库多参数参数化查询示例")
    print("="*50)
    
    # 运行各个示例
    example_tuple_params()
    example_list_params()
    example_dict_params()
    example_batch_operations()
    example_conditional_query()
    
    print("\n" + "="*50)
    print("参数化查询的重要性：")
    print("1. 防止SQL注入攻击")
    print("2. 提高代码可读性和可维护性")
    print("3. 数据库可以缓存预编译的SQL语句，提高性能")
    print("4. 自动处理数据类型转换")


if __name__ == "__main__":
    main()