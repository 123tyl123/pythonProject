def add_large_numbers():
    # 1. 用字符串读入两个超长整数
    s1 = input().strip()
    s2 = input().strip()

    # 将字符串反转，方便从低位到高位计算
    str1 = s1[::-1]
    str2 = s2[::-1]

    n1 = len(str1)
    n2 = len(str2)
    max_len = max(n1, n2)

    result = []
    carry = 0

    # 2. 从低位到高位依次相加
    for i in range(max_len):
        # 获取对应位上的数字，如果已经超出位数则视为0
        digit1 = int(str1[i]) if i < n1 else 0
        digit2 = int(str2[i]) if i < n2 else 0

        # 计算当前位和进位
        total = digit1 + digit2 + carry
        result.append(str(total % 10))
        carry = total // 10

    # 3. 如果最后还有进位，加到结果数组后面
    if carry:
        result.append(str(carry))

    # 4. 将结果数组反序，并去掉高位可能存在的无意义的0
    # 注意：题目要求处理高位为0的情况，如果是 "00083" + "00017" = "100"
    res_str = "".join(result[::-1])

    # 去除高位多余的0，但要保证结果至少保留一位（如结果为0时）
    res_str = res_str.lstrip('0')
    if res_str == "":
        print(0)
    else:
        print(res_str)


if __name__ == "__main__":
    add_large_numbers()