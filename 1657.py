word1 = "cabbba"
word2 = "abbccc"

class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        print(word1.replace('a', 'x'))

print(Solution().closeStrings(word1, word2))