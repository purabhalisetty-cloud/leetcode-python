class Solution:
    def sortColors(self, nums):
        counts = [0, 0, 0]
        for color in nums:
            counts[color] += 1
        index = 0
        for color in range(3):
            for repeat in range(counts[color]):
                nums[index] = color
                index += 1
