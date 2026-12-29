gain = [-5, 1, 5, 0, -7]

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        total = 0
        max = 0
        for i in gain:
            total += i
            if total > max:
                max = total
        return max

print(Solution().largestAltitude(gain))