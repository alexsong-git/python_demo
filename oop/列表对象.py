a = [1, 2, 3, 4, 5, 1, 2, 3, 1, 2, 3]
type(a)
help(list)

a.count(1)  # 计数
a.index(5)  # 元素 5 第一次出现的下标

a.append(6)  # 最末尾追加元素6
a.reverse()  # 颠倒次序
a.sort()  # 升序
a.sort(reverse=True)  # 降序
a.pop()  # 去除最后一个元素并返回
a.remove(5)  # 移除第一次出现的5
a.insert(1, 5)  # 下标为 1 的位置插入 5
a.clear()  # 清空列表
