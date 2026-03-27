import random

# 1. 随机生成100名学生的数据
# 表头：姓名, 性别, 100m, 3000m, 跳远, 跳高
header = ["姓名", "性别", "100m", "3000m", "跳远", "跳高"]
students_data = []

genders = ["男", "女"]
for i in range(1, 101):
    name = f"学生{i:03d}"
    gender = random.choice(genders)
    # 随机生成四个项目的报名情况，"√"表示参加，""表示不参加
    # 这里设置 0.3 的概率参加，以模拟有学生不参加任何项目的情况
    items = [("√" if random.random() < 0.3 else "") for _ in range(4)]
    students_data.append([name, gender] + items)

def print_row(row):
    """辅助函数：格式化打印一行数据"""
    print(f"{row[0]:<8}{row[1]:<4}{row[2]:<8}{row[3]:<8}{row[4]:<8}{row[5]:<8}")

# 2. 显示所有学生在运动会的基本情况
print("--- (2) 所有学生报名基本情况 ---")
print_row(header)
for student in students_data:
    print_row(student)

# 3. 求报名项目超过两项（含两项）的学生信息，并统计人数
print("\n--- (3) 报名项目超过两项（含两项）的学生信息 ---")
print_row(header)
count_2plus = 0
for student in students_data:
    # 计算列表中 "√" 出现的次数
    item_count = student[2:].count("√")
    if item_count >= 2:
        print_row(student)
        count_2plus += 1
print(f"统计：报名两项及以上的总人数为: {count_2plus} 人")

# 4. 分别输出男生和女生的报名情况
print("\n--- (4.1) 男生报名情况 ---")
print_row(header)
for student in students_data:
    if student[1] == "男":
        print_row(student)

print("\n--- (4.2) 女生报名情况 ---")
print_row(header)
for student in students_data:
    if student[1] == "女":
        print_row(student)

# 5. 输出所有报名3000m的学生姓名和性别
print("\n--- (5) 报名3000m的学生姓名和性别 ---")
print(f"{'姓名':<8}{'性别':<4}")
for student in students_data:
    # 3000m 对应列表索引为 3 的位置
    if student[3] == "√":
        print(f"{student[0]:<8}{student[1]:<4}")

# 6. 输出所有没有报名参加任何项目的学生基本信息
print("\n--- (6) 没有报名参加任何项目的学生信息 ---")
print_row(header)
no_participation_count = 0
for student in students_data:
    if student[2:].count("√") == 0:
        print_row(student)
        no_participation_count += 1
print(f"统计：未参加任何项目的总人数为: {no_participation_count} 人")