def solve_isomorphic():
    try:
        line = input().split()
        if not line: return
        start = int(line[0])
        end = int(line[1])
    except EOFError:
        return

    # 确保范围是从小到大
    a = min(start, end)
    b = max(start, end)

    for i in range(a, b + 1):
        square = i * i
        # 将数字转为字符串，判断平方数的末尾是否以 i 的字符串形式结尾
        if str(square).endswith(str(i)):
            print(i)

if __name__ == "__main__":
    solve_isomorphic()