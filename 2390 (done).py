s = "erase*****"

class Solution:
    def removeStars(self, s: str) -> str:
        stars = s.count('*')
        for i in range(stars):
            # print('--------------')
            index = s.find('*')
            # print(f'before: s = {s}')
            # print(s[index-1])
            # print(s[:index-1]+s[index+1:])
            s = s[:index-1]+s[index+1:]
            # print(f'after: s = {s}')
        return s

print(Solution().removeStars(s))