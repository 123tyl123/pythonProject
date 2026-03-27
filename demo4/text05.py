import random
import time
import sys

# 存储生成的数字
nums = []
total_count = 100

print("数据生成完毕：", end="", flush=True)

# 1. 模拟实时生成数据和进度条
for i in range(1, total_count + 1):
    # 生成 1 到 100 之间的随机整数
    nums.append(random.randint(1, 100))

    # 计算进度条
    # 这里的 50 是进度条的总长度（字符数）
    bar_length = 50
    filled_length = int(bar_length * i // total_count)
    # 使用 █ 符号表示进度
    bar = '█' * filled_length + ' ' * (bar_length - filled_length)

    # 使用 \r 实现光标回到行首，达到动态刷新的效果
    sys.stdout.write(f'\r数据生成中：|{bar}| {i}% ')
    sys.stdout.flush()

    # 每0.1秒生成一个
    time.sleep(0.1)

print("OK")  # 生成完成后显示 OK

# 2. 显示生成的100组数据
print("\n生成的100组数据是：")
for index, n in enumerate(nums):
    print(n, end=" ")
    # 每 20 个数字换一行，方便查看
    if (index + 1) % 20 == 0:
        print()

# 3. 从大到小排序并输出
print("\n排序后的数据是（从大到小）：")
nums.sort(reverse=True)  # reverse=True 表示降序排列

for index, n in enumerate(nums):
    print(n, end=" ")
    if (index + 1) % 20 == 0:
        print()

print("\n\nProcess finished.")