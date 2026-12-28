chars = ["a","a","b","b","c","c","c"]

class Solution:
    def compress(self, chars: list[str]) -> int:
        chars.append('')
        lastChar = chars[0]
        lastCharLength = 0
        ans = []
        for i in chars:
            if i == lastChar:
                lastCharLength += 1
            else:
                ans.append(lastChar)
                if lastCharLength>1:
                    if len(str(lastCharLength))>1:
                        for j in range(len(str(lastCharLength))):
                            ans.append(str(lastCharLength)[j])
                    else:
                        ans.append(str(lastCharLength)[0])
                lastCharLength = 1
                lastChar = i
        chars.clear()
        for i in ans:
            chars.append(i)
        print(chars)
        return len(ans)

print(Solution().compress(chars))