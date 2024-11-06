def square_sum(a: int, b: int):
    """求两个数的平方和

    举例：  a, b, x = square_sum(2, 3)

    :param a: 第一个参数，必须是整数
    :param b: 第二个参数，必须是整数
    :return: 返回一个元组，包含三个值：a的平方、b的平方、平方和
    """
    a = a ** 2
    b = b ** 2
    c = a + b
    # return c  # 返回
    # print("我会执行吗？")
    # return None
    return a, b, c


x = square_sum(2, 3)
print(x)
a, b, x = square_sum(2, 3)
print(a, b, x)
