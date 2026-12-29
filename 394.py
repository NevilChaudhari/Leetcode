s = "3[a]2[bc]"

class Solution:
    def decodeString(self, s: str) -> str:
        ans = ''
        count = 1
        
        def findStr(count:int, str: str):
            print(f'----------------- got: {str}')
            subStr = ''
            new_str = str
            for i in range(len(str)):
                if str[i]=='[':
                    count = int(str[i-1])
                    index = str.rfind(']')
                    subStr = str[i+1:index]
                    subStrReplace = str[i-1:index+1]
                    print(subStr)
                    print(f'count: {count}')
                    print(f'sending: {subStr}')
                    print(f'replacing: {subStrReplace}')
                    returned = findStr(count, subStr)
                    print(f'returned: {returned}')
                    new_str = str.replace(subStrReplace, returned*count)
                    print(f'replaced: {new_str}')
                    break
            return (new_str)
        
        print(findStr(count, s))
        
        return ans

print(Solution().decodeString(s))