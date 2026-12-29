nums = [3, 1, 3, 4, 3]
k = 6

class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        pairs = 0
        dictNums = dict(enumerate(nums))
        print(dictNums)

print(Solution().maxOperations(nums, k))