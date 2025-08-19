# 给你一个下标从 1 开始的整数数组 numbers ，该数组已按 非递减顺序排列  ，请你从数组中找出满足相加之和等于目标数 target 的两个数。如果设这两个数分别是 numbers[index1] 和 numbers[index2] ，则 1 <= index1 < index2 <= numbers.length 。
# 以长度为 2 的整数数组 [index1, index2] 的形式返回这两个整数的下标 index1 和 index2。
# 你可以假设每个输入 只对应唯一的答案 ，而且你 不可以 重复使用相同的元素。
# 你所设计的解决方案必须只使用常量级的额外空间。

def twoSum(numbers, target):
    """
    :type numbers: List[int]
    :type target: int
    :rtype: List[int]
    """

    left = 0
    right = len(numbers) - 1
    while 1:
        sum_result = numbers[left] + numbers[right]
        if sum_result < target:
            left = left + 1
        elif sum_result > target:
            right = right - 1
        else:
            return [left + 1, right + 1]



if __name__ == '__main__':
    # numbers, target = [2,7,11,15], 9
    # numbers, target = [2,3,4], 6
    numbers, target = [-1,0], -1
    print(twoSum(numbers, target))

