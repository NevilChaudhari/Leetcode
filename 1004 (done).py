nums = [1,1,0,1]
k = 1

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        ignored = 0
        longestwithkzeros = []
        maxLength = 0
        firstN = 0
        if nums.count(0) <= k:
            return len(nums)
        for i in range(len(nums)):
            if nums[i] == 0:
                if ignored < k:
                    ignored += 1
                else:
                    firstN = i
                    break
            longestwithkzeros.append(nums[i])
            firstN = i
        maxLength = len(longestwithkzeros)
        
        for i in range(firstN, len(nums)):
            longestwithkzeros.append(nums[i])
            if nums[i] == 0:
                index = longestwithkzeros.index(0)
                longestwithkzeros = longestwithkzeros[index+1:]
            if len(longestwithkzeros) > maxLength:
                maxLength = len(longestwithkzeros)
        
        return maxLength

print(Solution().longestOnes(nums, k))