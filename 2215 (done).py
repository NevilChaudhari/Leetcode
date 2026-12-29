nums1 = [1, 2, 3, 3]
nums2 = [1, 1, 2, 2]

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        nums1 = set(nums1)
        nums2 = set(nums2)
        uniqueNum1 = []
        ans = []
        for i in nums1:
            if i not in nums2:
                uniqueNum1.append(i)
            else:
                nums2.remove(i)
        ans.append(uniqueNum1)
        ans.append(list(nums2))
        return ans

print(Solution().findDifference(nums1, nums2))