# 导入Flask相关模块
from flask import Flask, render_template, request, redirect, url_for, session
import pymysql
import traceback  # 导入traceback模块用于详细错误信息输出
# 导入数据库连接模块
from db_connection import get_db_connection, close_db_connection, get_db_cursor
# 创建Flask应用实例
app = Flask(__name__)
# 设置应用密钥，用于会话管理
app.secret_key = 'your-secret-key-here'

# 注意：数据库连接函数已移至db_connection.py模块中

# 定义从数据库获取客户数据的函数
def get_customers_from_db(account_number=None):
    """从数据库获取客户数据，支持按账号查询，账号默认为空时查询所有数据"""
    
    # 以下是原始数据库查询代码
    conn = None
    try:
        # 打印调试信息
        print(f"查询参数: account_number={account_number}")
        
        # 获取数据库连接
        conn = get_db_connection()
      
        # 从db_connection模块获取游标对象
        cursor = get_db_cursor(conn)  # 默认使用DictCursor
        
        # 根据是否提供账号编号构建SQL查询语句
        if account_number:
            # 如果提供了账号编号，添加WHERE条件进行筛选，有值就为真，为空就为假
            sql = """
                SELECT id, account_number, first_level, now_level, 
                       after_sales_service_time, cooperate_background 
                FROM account_service_info 
                WHERE account_number = %s
                ORDER BY id ASC
            """
            #sql参数化查询，将要进行参数化的字段使用%s占位符，下列脚本利用元组传递参数化的字段
            cursor.execute(sql, (account_number,))
        else:
            # 如果没有提供账号编号，查询所有客户数据
            sql = """
                SELECT id, account_number, first_level, now_level, 
                       after_sales_service_time, cooperate_background 
                FROM account_service_info 
                ORDER BY id ASC
            """

            cursor.execute(sql)
        
        # 获取查询结果，输出列表,【{每一行查询结果键:值},{}】
        results = cursor.fetchall()
      
        
        # 创建客户列表，转换数据格式，数据用于返回到前端展示
        customers = []
        # 使用enumerate遍历结果，为每条记录添加索引
        for idx, row in enumerate(results):
            # 创建客户字典，映射数据库字段到模板所需格式
            customer = {
                'id': row['id'],                    # 客户ID
                'account_number': row['account_number'],  # 账号编号
                'first_level': row['first_level'],  # 初始级别
                'now_level': row['now_level'],      # 当前级别
                'after_sales_service_time': row['after_sales_service_time'],  # 售后服务时间
                'cooperate_background': row['cooperate_background'],  # 合作背景
                # 为保持与模板兼容性，添加以下字段的默认值
                'name': row['account_number'],      # 将name映射为账号编号
                'email': 'N/A',                     # 默认为N/A
                'phone': 'N/A'                      # 默认为N/A
            }
            customers.append(customer)
        
        return customers
    except pymysql.MySQLError as e:
        # 捕获并打印MySQL异常
        print(f"MySQL数据库错误: {e}")
        print(f"错误代码: {e.args[0]}, 错误信息: {e.args[1]}")
        return []
    except Exception as e:
        # 捕获并打印其他异常
        print(f"查询过程中发生错误: {e}")
        traceback.print_exc()
        return []
    finally:
        # 确保关闭数据库连接
        close_db_connection(conn)
        print("数据库连接已关闭")

# SQL执行函数
def delsql(sql, params=None):
    """执行SQL语句（主要用于删除、插入、更新操作）"""
    conn = None
    try:
        # 从db_connection模块获取数据库连接
        conn = get_db_connection()
        
        # 使用db_connection模块中的get_db_cursor函数获取标准游标
        cursor = get_db_cursor(conn, cursor_type=pymysql.cursors.Cursor)
        
        # 执行SQL语句，根据是否有参数选择不同的执行方式
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        # 提交事务
        conn.commit()
        
        # 获取受影响的行数
        result = cursor.rowcount
        
        # 关闭游标
        cursor.close()
        
        return result
    except Exception as e:
        # 捕获异常并打印错误信息
        print(f"Database operation failed: {e}")
        traceback.print_exc()
        return -1  # 返回-1表示操作失败
    finally:
        # 使用db_connection模块中的close_db_connection函数安全关闭连接
        close_db_connection(conn)

# 调用delsql函数示例（当前被注释掉）
# delsql("DELETE FROM test_table WHERE id = 1")

# 定义首页路由
@app.route('/')
def index():
    """首页路由处理函数"""
    # 检查用户是否已登录（session中是否有'username'）
    if 'username' in session:
        # 如果已登录，重定向到客户管理页面
        return redirect(url_for('customer_management'))
    else:
        # 如果未登录，重定向到登录页面
        return redirect(url_for('login'))

# 定义登录页面路由
@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面路由处理函数"""
    # 检查是否为POST请求
    if request.method == 'POST':
        # 从表单中获取用户名和密码
        username = request.form['username']
        password = request.form['password']
        
        # 这里使用硬编码的用户名和密码进行验证（实际应用中应该从数据库验证）
        # 定义管理员账户和密码
        admin_username = 'admin'
        admin_password = 'admin@123'
        
        # 验证用户名和密码，获取的表单用户密码是否和设置的一致，时就存入session
        if username == admin_username and password == admin_password:
            # 验证成功，将用户名存入session
            session['username'] = username
            # 登录成功，重定向到客户管理页面
            return redirect(url_for('customer_management'))
        else:
            # 验证失败，重新渲染登录页面并显示错误信息，停留在登录页面
            return render_template('login.html', error='用户名或密码错误')
    
    # 如果是GET请求，直接渲染登录页面
    return render_template('login.html')

# 定义客户管理页面路由
@app.route('/customer_management')
def customer_management():
    """客户管理页面路由处理函数"""
    # 检查用户是否已登录
    if 'username' not in session:
        # 如果未登录，重定向到登录页面
        return redirect(url_for('login'))
    username = session['username']
    #前面登录页，登录成功存入的session
    
    # 打印完整的请求参数，用于调试
    print(f"完整请求参数: {dict(request.args)}")
    # 从请求参数中获取账号编号（如果有），从页面请求url中获取参数
    account_number = request.args.get('account_number', '').strip()
    print(f"路由收到的查询参数: account_number={account_number}")
    
    try:
        # 根据是否提供账号编号调用相应的函数获取客户数据
        if account_number:
            # 如果提供了账号编号，调用带账号参数的函数
            print(f"调用带参查询: {account_number}")
            customers = get_customers_from_db(account_number)
        else:
            # 如果没有提供账号编号，调用默认函数获取所有客户数据
            print("调用默认查询（获取所有数据）")
            customers = get_customers_from_db()
        
        print(f"查询返回的客户数量: {len(customers)}")
        
        # 渲染客户管理页面，并传递客户数据和当前用户名
        return render_template('customer_management.html', 
                              customers=customers, 
                              username=username)
    except Exception as e:
        print(f"路由处理过程中发生错误: {e}")
        traceback.print_exc()
        # 返回错误页面
        return render_template('customer_management.html', 
                              customers=[], 
                              username=username,
                              error="查询过程中发生错误，请稍后重试")

# 定义登出路由
@app.route('/logout')
def logout():
    """登出功能路由处理函数"""
    # 从session中移除用户名
    session.pop('username', None)
    # 重定向到登录页面
    return redirect(url_for('login'))

# 启动Flask应用
if __name__ == '__main__':
    # 设置应用为调试模式，这样在代码修改后会自动重启
    # 使用端口5001避免与已占用的端口5000冲突
    app.run(debug=True, port=5001)