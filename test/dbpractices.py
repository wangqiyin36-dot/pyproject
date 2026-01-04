from dbutils.pooled_db import PooledDB
import pymysql
import traceback

class SqlConnect:
    def __init__(self):
        self.sqlcon=PooledDB(
            creator=pymysql,
            maxconnections=10,#连接池最大可用连接数：最多同时有 10 个连接被使用（比如 10 个并发请求同时操作数据库）。
            mincached=2,#连接池初始化时的空闲连接数：创建连接池时，会先提前创建 2 个空闲连接放在池里。
            maxcached=5,#连接池最大空闲连接数：池里最多保留 5 个 “闲置不用” 的连接，超出的空闲连接会被自动关闭。
            maxshared=3,#最多有 N 个连接可以被多线程共享（同一时刻，多个线程复用同一个连接
            host='host',
            port=3306,
            user='user',
            password='password',
            db='db名',
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )

        #数据库连接关闭
    def closeconnect(self):
        try:
            if self.sqlcon:
                self.sqlcon.close()
        except Exception as e:
            print(f"关闭数据库连接时发生错误: {e}")
            traceback.print_exc()#打印完整堆栈报错
            raise e#重新抛出异常，让调用者知道连接关闭失败

    def execute_sql(self, sql, params=None):
        """
        执行SQL语句（支持查询和非查询）
        
        Args:
            sql (str): 要执行的SQL语句
            params (tuple, optional): SQL语句中的参数，用于防止SQL注入
            
        Returns:
            list or None: 如果是查询语句，返回查询结果（列表）；如果是非查询语句，返回None
            
        Raises:
            Exception: 执行SQL语句时发生错误时抛出异常
        """
        conn = None
        cur = None
        try:
            # 获取数据库连接
            conn = self.sqlcon.connection()
            # 创建游标
            cur = conn.cursor()
            # 执行SQL语句
            cur.execute(sql, params)
            
            # 判断SQL类型并处理
            if sql.strip().upper().startswith("SELECT"):
                # 查询语句返回结果集
                return cur.fetchall()
            else:
                # 非查询语句提交事务
                conn.commit()
                return None
        except Exception as e:
            # 发生错误时回滚事务
            if conn:
                try:
                    conn.rollback()
                except Exception as rollback_err:
                    print(f"回滚事务时发生错误: {rollback_err}")
                    traceback.print_exc()
            
            print(f"执行SQL语句时发生错误: {e}")
            traceback.print_exc()
            raise e
        finally:
            # 确保游标和连接正确关闭
            if cur:
                try:
                    cur.close()
                except Exception as cursor_err:
                    print(f"关闭游标时发生错误: {cursor_err}")
                    traceback.print_exc()
            # 注意：连接池的连接不需要手动关闭，会自动归还到连接池




if __name__ == "__main__":
    try:
        cusfilter=SqlConnect()
        sql = """
                        SELECT *
                        FROM account_service_info 
                        WHERE account_number = %s
                        ORDER BY id ASC
                    """
        params=('ACC-0000035756',)
        result=cusfilter.execute_sql(sql,params)
        print(result)
    finally:
        cusfilter.closeconnect()        
