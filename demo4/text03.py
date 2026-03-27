def arrayPairSum(nums):
    nums.sort()
    return sum(nums[::2])

nums1 = [1, 4, 3, 2]
print(f"输入：{nums1}")
print(f"输出：{arrayPairSum(nums1)}")

