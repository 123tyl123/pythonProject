# 验证int类型所占内存空间的变化情况
# 已知整数0占用24字节, 其他较小整数占28字节
# 然后随着值的增加以4字节为单位增大内存

import sys
import time

print("验证int类型所占内存空间的变化情况")
print("=" * 50)

# 首先测试0和较小整数
print("\n较小整数的内存占用：")
for num in [0, 1, 2, 4, 8, 16, 32, 127, 128, 255, 256]:
    print(f"{num:>10} 内存大小: {sys.getsizeof(num):>4} 字节")

# 测试随着值增加，内存以4字节为单位增大
print("\n随着值增加的内存变化（倍增）:")
i = 1
max_value = 2 ** 1000  # 设置一个大的最大值

while i <= max_value:
    size = sys.getsizeof(i)
    print(f"{i:>30} 内存大小: {size:>4} 字节")
    
    # 每次显示5个数据后暂停以便观察
    if i > 1 and i % (2**20) == 0:
        time.sleep(0.3)
    
    i *= 2
    
    # 防止输出过多，当内存大小稳定时可以停止
    if i > 2 ** 100:
        break

print("\n" + "=" * 50)
print("验证完成！")
print("可以观察到：整数占用内存随着值的增加以4字节为单位增大。")
