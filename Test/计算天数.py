def calculate_day_of_year():
    # 读取输入
    try:
        input_data = input().split()
        if len(input_data) < 3:
            return
        year = int(input_data[0])
        month = int(input_data[1])
        day = int(input_data[2])
    except EOFError:
        return

    # 每个月的天数（索引 0 留空，索引 1 为 1 月，以此类推）
    # 2 月先设为 28 天
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    # 判断是否为闰年
    # 规则：(能被4整除且不能被100整除) 或者 能被400整除
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        days_in_month[2] = 29

    # 计算天数
    # 将之前所有月的天数累加，再加上当前月的天数
    total_days = sum(days_in_month[:month]) + day

    print(total_days)

if __name__ == "__main__":
    calculate_day_of_year()