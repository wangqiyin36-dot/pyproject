import pymysql.cursors
def delsql():
    print("begin connection")
    connection = pymysql.connect(host='fdbd:dc02:ff:1:2:225:139:17',
                             port=3306,
                             user='eps_ldi_data_w',
                             password='9aBRREnIkKy6Kz0_R16NbhF3WLsNSOvD',
                             database='eps_ldi_data',
                             charset='utf8mb4',
                             cursorclass=pymysql.cursors.DictCursor)
    with connection.cursor() as cursor:
        print("begin cursor")
        sql = "delete FROM `account_service_info` WHERE account_number='ACC-0000003686'"
        cursor.execute(sql)
        connection.commit()
        print(cursor.rowcount, "删除成功。")
        result = cursor.fetchall()

        if result:
            print(f"查询到 {len(result)} 条记录：")
            for row in result:
                # 打印每条记录
                print(row)  # row 是字典形式的每一行
        else:
            print("没有找到匹配的记录。")
    connection.close()

delsql()





