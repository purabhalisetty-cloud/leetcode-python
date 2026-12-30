class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        count = 0
        for number in nums:
            if count == 0 or number != nums[count - 1]:
                nums[count] = number
                count += 1
        return count
