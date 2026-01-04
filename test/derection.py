from typing import Any


def my_decoration(func):
    def wrapper(*args, **kwargs):
        print("装饰器开始")
        result = func(*args, **kwargs)
        print("装饰器结束")
        return result
    return wrapper

#装饰器的使用示例
@my_decoration
def print_person_info(person):
    print(f"姓名: {person['name']}, 年龄: {person['age']}, 城市: {person['city']}")
person = [{'name': '张三', 'age': 25, 'city': '北京'},
          {'name': '李四', 'age': 30, 'city': '上海'},
          {'name': '王五', 'age': 28, 'city': '广州'}]
for index, person_info in enumerate[dict[str, Any]](person):
    print(f"索引 {index}: 姓名={person_info['name']}, 年龄={person_info['age']}, 城市={person_info['city']}")



    
# end def