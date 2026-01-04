import sys
print('Python版本:', sys.version)
print('Python路径:', sys.path)

try:
    import DBUtils
    print('成功导入DBUtils')
    print('DBUtils版本:', getattr(DBUtils, '__version__', '未知'))
    
    try:
        from DBUtils.pooled_db import PooledDB
        print('成功导入DBUtils.pooled_db.PooledDB')
    except ImportError as e:
        print('导入DBUtils.pooled_db.PooledDB失败:', e)
        
    # 检查DBUtils的结构
    print('DBUtils模块内容:', dir(DBUtils))
    
except ImportError as e:
    print('导入DBUtils失败:', e)
    import traceback
    traceback.print_exc()