a = (1, 2, 3)
a.count(2)
a.index(2)
help(tuple)

# 字符串
str1 = 'Hello World!'
sub = 'World'

str1.count('o')
str1.index('o')
str1[2:5]

str1.find(sub)  # 返回第一次出现的位置，如果不存在返回 -1
str1.find("x")
str1.split()  # 分割字符串
str1.split('o')
list1 = ['Hello', 'World!']
'-'.join(list1)  # 合并
str2 = '   abc  def   \t \n  '
str2.strip()  # 去除左右的不可见字符
str1.replace(sub, '世界')  # 替换

help(str)
