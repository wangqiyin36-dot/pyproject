import pymysql.cursors
#项目管理数据库查询
def searchsql():
    print("begin connection")
    connection = pymysql.connect(host='fdbd:dc03:ff:501:94af:47a2:3c0a:7534',
                             port=10127,
                             user='cloud_pdp_vol_w',
                             password='KyhH1R71j8amjuo_aWzL4A99BMT7PxPZ',
                             database='cloud_pdp_volc',
                             charset='utf8mb4',
                             cursorclass=pymysql.cursors.DictCursor)
    with connection.cursor() as cursor:
        print("begin cursor")
        sql = "delete FROM `cloud_pdp_volc`.`customer` where `number`='ACC-0000003686'"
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


searchsql()





