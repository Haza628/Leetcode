# 给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。

# 你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。

# 你可以按任意顺序返回答案。

 

def twoSum(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: List[int]
    """
    hashset={}
    for i in range(len(nums)):
        print(hashset.get(target-nums[i]))
        if hashset.get(target-nums[i]) is not None :
            return [hashset.get(target-nums[i]),i]
        hashset[nums[i]]=i

if __name__ == '__main__':
    nums, target = [2,7,11,15], 9
    print(twoSum(nums, target))

        