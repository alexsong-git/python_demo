while True:
    try:
        input_str = input("请输入一个数字：")
        if input_str == 'q':
            break

        num = int(input_str)
        print('输入的数字：', num)
        print("返回：", 10 / num)
    except ValueError:
        print("非法的整数!!!!!")
    except:
        print("未知错误，请重试")
    else:
        print("没有发生异常")
    finally:
        print("我始终执行")
        print()

try:
    # 可能发生异常的语句
    pass  # 空语句
except ValueError:
    # 对异常进行处理
    pass
except NameError:
    # 对异常进行处理
    pass
except:
    # 对未处理的异常进行处理
    pass
else:
    # 未发生异常时执行
    pass
finally:
    # 始终执行
    pass
