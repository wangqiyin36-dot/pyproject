# 定义原始字典
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
# 更新字典，添加新键值对
thisdict.update({"color": "red"})
# 删除指定键
if "model" in thisdict:
    del thisdict["model"]

# 输出原始字典内容
print("字典内容:", thisdict)

# 输出字典的所有键（keys）
print("字典的键（keys）:", list(thisdict.keys()))