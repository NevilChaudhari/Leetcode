s = "EPY2giL"

class Solution:
    def reverseWords(self, s: str) -> str:
        result = ''
        words = []
        lastPos = 0
        for i in range(len(s)):
            if s[i] == ' ':
                words.append(s[lastPos:i])
                lastPos = i+1
        i=len(s)-1
        while (s[i] != ' ' and i>=0):
            i-=1
        words.append(s[i+1:])
        words.reverse()
        words = [x for x in words if x]
        for i in range(len(words)):
            if i == len(words)-1:
                result += words[i]
            else:
                result += words[i] + ' '
        return result

print(f'"{Solution().reverseWords(s)}"')