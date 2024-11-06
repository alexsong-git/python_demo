def f1(a, b, c):
    print(a, b, c)


# 位置解包裹
args = (1, 2, 3)
f1(*args)

# 关键字解包裹
args = {'a': 1, 'b': 2, "c": 3}
f1(**args)


# 位置  位置解包裹  关键字   关键字解包裹
def f1(a, b, c, d, e, f, g, h, i, j, k):
    print(a, b, c, d, e, f, g, h, i, j, k)


args1 = (1, 2, 3)
args2 = {"h": 110, 'i': 111, 'j': 112, 'k': 113}
f1(100, 200, *args1, f=20, g=30, **args2)
