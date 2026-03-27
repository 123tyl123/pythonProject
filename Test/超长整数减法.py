import sys


def subtract_large_numbers():
    # 从标准输入读取两行
    try:
        input_data = sys.stdin.read().split()
        if len(input_data) < 2:
            return

        # 将输入的字符串转换为 int 类型
        # Python 的 int() 会自动去除前导 0，并正确识别数值
        a = int(input_data[0])
        b = int(input_data[1])

        # 计算结果
        result = a - b

        # 输出结果
        # Python 的 print 直接输出整数时：
        # 1. 若为正，显示数字；若为负，显示负号；若为0，显示0。
        # 2. 不会携带多余的前导零，符合“紧密输出”、“最高位不为0”的要求。
        print(result)

    except EOFError:
        pass
    except ValueError:
        pass


if __name__ == "__main__":
    subtract_large_numbers()