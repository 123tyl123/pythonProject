# # 输入长、宽、高，计算并输出长方体的表面积和体积

# def main():
#     try:
#         length = float(input("请输入长："))
#         width = float(input("请输入宽："))
#         height = float(input("请输入高："))
#     except ValueError:
#         print("输入无效，请输入数字。")
#         return

#     if length < 0 or width < 0 or height < 0:
#         print("长宽高不能为负数。")
#         return

#     surface_area = 2 * (length * width + length * height + width * height)
#     volume = length * width * height

#     print(f"长方体的表面积为：{surface_area}")
#     print(f"长方体的体积为：{volume}")


# if __name__ == "__main__":
#     main()
