s = "leetcode"
k = 3

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vovels = 'aeiouAEIOU'
        maxCount = 0
        count = 0
        for i in range(len(s[:k])):
            if s[i] in vovels:
                count += 1
        maxCount = count
        for i in range(k, len(s)):
            if s[i] in vovels:
                count += 1
            if s[i-k] in vovels:
                count -= 1
            if count > maxCount:
                maxCount = count
        return maxCount

print(Solution().maxVowels(s, k))