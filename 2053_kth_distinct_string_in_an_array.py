class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = {}
        for word in arr:
            counts[word] = counts.get(word, 0) + 1
        for word in arr:
            if counts[word] == 1:
                k -= 1
                if k == 0:
                    return word
        return ""
