class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = [[]]
        for number in nums:
            new_subsets = []
            for subset in result:
                new_subsets.append(subset + [number])
            result.extend(new_subsets)
        return result
