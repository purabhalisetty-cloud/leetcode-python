class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current = nums[0]
        best = current
        for number in nums[1:]:
            current = max(number, current + number)
            best = max(best, current)
        return best
