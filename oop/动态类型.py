a = 1
print(id(1))
print(id(a))
a = 'abc'
print(id(a))

s = """静夜思⑴
床前明月光⑵，疑是地上霜⑶。
举头望明月⑷，低头思故乡。
"""
s1 = """静夜思⑴
床前明月光⑵，疑是地上霜⑶。
举头望明月⑷，低头思故乡。
"""

s == s1
print(id(s))
print(id(s1))

s is s1  # 判断两个引用是否指向了同一个对象
a is 'abc'
