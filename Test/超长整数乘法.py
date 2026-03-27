import sys


def multiply_large_numbers():
    # 使用 sys.stdin.read() 一次性读取所有输入，然后按行分割
    # 这样可以方便地处理多行输入，并自动处理末尾的换行符
    input_data = sys.stdin.read().splitlines()

    # 过滤掉空行（防止输入末尾有额外的换行符导致报错）
    lines = [line.strip() for line in input_data if line.strip()]

    if len(lines) < 2:
        return

    # 将字符串直接转换为 Python 的 int 类型
    # Python 的 int() 会自动忽略前导零，例如 int("00083") -> 83
    num1 = int(lines[0])
    num2 = int(lines[1])

    # 直接进行乘法运算
    result = num1 * num2

    # 输出结果（Python 会自动格式化为标准整数，无前导零）
    print(result)


if __name__ == "__main__":
    multiply_large_numbers()