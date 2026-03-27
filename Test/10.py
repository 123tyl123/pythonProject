def simple_calculator():
    # 读取输入并拆分为列表
    # 输入格式: 23 5 *
    input_data = input().split()

    data1 = int(input_data[0])
    data2 = int(input_data[1])
    op = input_data[2]

    if op == '+':
        print(data1 + data2)
    elif op == '-':
        print(data1 - data2)
    elif op == '*':
        print(data1 * data2)
    elif op == '/':
        # 先计算结果
        result = data1 / data2
        # 判断是否能整除（即是否等同于其整数形式）
        if data1 % data2 == 0:
            print(int(result))
        else:
            # 不能整除时保留两位小数
            print(f"{result:.2f}")


if __name__ == "__main__":
    simple_calculator()