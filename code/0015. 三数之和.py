# 给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 满足 i != j、i != k 且 j != k ，同时还满足 nums[i] + nums[j] + nums[k] == 0 。请你返回所有和为 0 且不重复的三元组。

# 注意：答案中不可以包含重复的三元组。

def threeSum(nums):
    """
    :type nums: List[int]
    :rtype: List[List[int]]
    """

    result = []
    
    for i in range(len(nums)):
        hashset = {}
        for j in range(i+1,len(nums)):
            if hashset.get(0 - nums[j] - nums[i]) is not None:
                result.append([nums[i], nums[j], 0 - nums[j] - nums[i]])
            hashset[nums[j]] = nums[j]
    return result

if __name__ == '__main__':
    nums = [-1,0,1,2,-1,-4]
    print(threeSum(nums))

