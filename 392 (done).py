s = "abc"
t = "ahbgdc"

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        startIndex = -1
        for i in s:
            isFound = t.find(i, startIndex+1)
            print(isFound)
            if isFound != -1:
                # t = t[:isFound]+t[isFound+1:]
                startIndex = isFound
            else:
                return False
        return True

print(Solution().isSubsequence(s, t))