import sys


def calculate():
    # 从标准输入读取三行
    try:
        # 使用 sys.stdin.read().split() 可以自动处理换行和空格
        # 但题目要求分行读取，我们使用 strip() 去掉可能的首尾空白
        m_str = sys.stdin.readline().strip()
        op = sys.stdin.readline().strip()
        n_str = sys.stdin.readline().strip()

        if not m_str or not op or not n_str:
            return

        # 将字符串转换为 Python 的内置大整数类型
        # Python 的 int 类型支持任意长度的整数，自动处理负号
        m = int(m_str)
        n = int(n_str)

        # 根据运算符进行计算
        if op == '+':
            result = m + n
        elif op == '-':
            result = m - n
        elif op == '*':
            result = m * n
        else:
            return

        # 输出结果
        # Python 的 print 会自动处理负号及数字格式
        print(result)

    except EOFError:
        pass
    except ValueError:
        pass


if __name__ == "__main__":
    calculate()