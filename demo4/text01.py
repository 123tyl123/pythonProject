# 输入句子
sentence = input("请输入一句英文句子: ")

# 将句子按空格分割成单词列表
words = sentence.split()

if not words:
    print("没有检测到单词。")
else:
    # 使用 max 函数，key 设置为长度 len，找到长度最大的单词
    longest_word = max(words, key=len)

    print(f"最长的单词是: {longest_word}")
    print(f"它的长度是: {len(longest_word)}")