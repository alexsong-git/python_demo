def 乘法表():
    for i in range(1, 10):  # 控制行
        for j in range(1, i + 1):  # 控制行中的列
            print(f"{j} * {i} = {j*i}", end="\t")
        print()  # 换行


print("亲爱的，我教你99乘法表")
乘法表()
print("没学会？")
乘法表()
print("再来一次")
乘法表()
