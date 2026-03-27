def calculate_expression():
    # 读取输入
    try:
        line = input().split()
        if not line:
            return
        a = int(line[0])
        n = int(line[1])
    except EOFError:
        return

    # 初始化结果为第一项 (长度为 n 的数字)
    # 例如：如果 a=5, n=6，result 初始为 555555
    result = int(str(a) * n)

    # 依次减去长度为 n-1 到 1 的项
    for i in range(n - 1, 0, -1):
        term = int(str(a) * i)
        result -= term

    # 输出结果
    print(result)


if __name__ == "__main__":
    calculate_expression()