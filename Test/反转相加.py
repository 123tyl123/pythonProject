def is_palindrome(n):
    """判断数字是否为回文数"""
    s = str(n)
    return s == s[::-1]


def reverse_number(n):
    """返回数字的反转值"""
    return int(str(n)[::-1])


def solve():
    try:
        # 读取输入的整数
        line = input().strip()
        if not line:
            return
        n = int(line)
    except EOFError:
        return

    # 如果本身就是回文数，直接输出
    if is_palindrome(n):
        print(n)
        return

    # 循环迭代
    step = 1
    current_num = n

    while True:
        reversed_num = reverse_number(current_num)
        sum_val = current_num + reversed_num

        # 格式化输出迭代过程
        print(f"{step}:{current_num}+{reversed_num}={sum_val}")

        # 判断相加后的结果是否为回文
        if is_palindrome(sum_val):
            print(sum_val)
            break

        # 更新数值准备下一次迭代
        current_num = sum_val
        step += 1


if __name__ == "__main__":
    solve()