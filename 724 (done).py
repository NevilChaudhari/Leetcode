nums = [1, 7, 3, 6, 5, 6]

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        res = -1
        sum1 = 0
        sum2 = 0
        for i in range(len(nums)):
            sum1 = sum(nums[:i])
            sum2 = sum(nums[i+1:])
            if sum1 == sum2:
                res = i
                return res
        return res

print(Solution().pivotIndex(nums))