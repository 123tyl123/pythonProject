s = "http://sports.sina.com.cn/"

# 正向
sports_forward = s[7:13]
# 反向
sports_reverse = s[-19:-13]

print(f"sports (正向): {sports_forward}")
print(f"sports (反向): {sports_reverse}")

# 正向
sina_forward = s[14:18]
# 反向
sina_reverse = s[-12:-8]

print(f"sina (正向): {sina_forward}")
print(f"sina (反向): {sina_reverse}")

s_upper = s.upper()

print(s_upper) 
# 输出: HTTP://SPORTS.SIN

# 1. 获取并输出总字符个数
total_count = len(s)
print(f"字符串的总字符个数为: {total_count}")

# 2. 拼接子字符串“index”
new_s = s + "index"
print(f"拼接后的字符串: {new_s}")