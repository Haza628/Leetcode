# 给定一个长度为 n 的整数数组 height 。有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i]) 。

# 找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。

# 返回容器可以储存的最大水量。

# 说明：你不能倾斜容器。

def maxArea(height):
    """
    :type height: List[int]
    :rtype: int
    """

    left = 0
    right = len(height) - 1
    max_area = 0
    while 1:
        h = min(height[left], height[right])
        current_area = h * (right - left)
        if current_area > max_area:
            max_area = current_area
        if height[left] < height[right]:
            left = left + 1
        else:
            right = right - 1
        if left == right:
            return max_area

if __name__ == '__main__':
    # height = [1,8,6,2,5,4,8,3,7]
    height = [1,1]

    print(maxArea(height))







            


