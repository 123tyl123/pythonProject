def solve():
    # 从控制台读取输入的整数N
    try:
        n = int(input())
    except EOFError:
        return

    # 根据题目要求，遍历所有可能的A和B
    # 条件：0 < A < B < 9
    for a in range(1, 9):
        for b in range(a + 1, 9):
            # 构建两个两位数
            num1 = 10 * a + b
            num2 = 10 * b + a

            # 判断乘积是否等于输入的N
            if num1 * num2 == n:
                # 输出结果，要求紧密输出，不使用分隔符
                print(f"{a}{b}")
                return


if __name__ == "__main__":
    solve()