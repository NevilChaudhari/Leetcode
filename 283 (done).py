nums = [0]

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        length = len(nums)
        count = 0
        i = 0
        while i < (length-count):
            if nums[i] == 0:
                nums.pop(i)
                nums.append(0)
                count += 1
                i-=1
            i+=1
print(Solution().moveZeroes(nums))