#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库连接模块

本模块用于封装数据库连接相关功能，提供统一的数据库连接和管理接口
"""

import pymysql
import traceback


def get_db_connection():
    """
    建立并返回数据库连接
    
    Returns:
        pymysql.connections.Connection: 数据库连接对象
    
    Raises:
        pymysql.MySQLError: 数据库连接失败时抛出异常
    """
    try:
        # 创建数据库连接，指定主机、用户、密码、数据库名和端口
        conn = pymysql.connect(
            host='fdbd:dc02:ff:1:2:225:139:17',
            port=3306,
            user='eps_ldi_data_w',
            password='9aBRREnIkKy6Kz0_R16NbhF3WLsNSOvD',
            database='eps_ldi_data',
            charset='utf8mb4'  # 字符编码，支持中文
        )
        return conn
    except pymysql.MySQLError as e:
        # 捕获并记录MySQL连接异常
        print(f"数据库连接失败: {e}")
        print(f"错误代码: {e.args[0]}, 错误信息: {e.args[1]}")
        traceback.print_exc()
        raise  # 重新抛出异常，让调用者知道连接失败


def close_db_connection(conn):
    """
    安全关闭数据库连接
    
    Args:
        conn (pymysql.connections.Connection): 需要关闭的数据库连接对象
    """
    if conn:
        try:
            conn.close()
        except Exception as e:
            # 记录关闭连接时的异常
            print(f"关闭数据库连接时发生错误: {e}")

#定义获取的游标类型
def get_db_cursor(conn, cursor_type=pymysql.cursors.DictCursor):
    """
    从数据库连接获取游标
    
    Args:
        conn (pymysql.connections.Connection): 数据库连接对象
        cursor_type: 游标的类型，默认为DictCursor
    
    Returns:
        pymysql.cursors.Cursor: 数据库游标对象
    
    Raises:
        Exception: 获取游标失败时抛出异常
    """
    try:
        return conn.cursor(cursor_type)
    except Exception as e:
        print(f"获取数据库游标失败: {e}")
        traceback.print_exc()
        raise


# 如果直接运行此模块，执行测试连接
def test_connection():
    """
    测试数据库连接功能
    """
    print("开始测试数据库连接...")
    conn = None
    try:
        conn = get_db_connection()
        print("数据库连接成功!")
        print(f"连接信息: {conn.host}:{conn.port}")
        print(f"数据库: {conn.db}")
        return True
    except Exception as e:
        print(f"数据库连接测试失败: {e}")
        return False
    finally:
        close_db_connection(conn)


if __name__ == "__main__":
    test_connection()