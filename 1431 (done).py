candies = [2, 3, 5, 1, 3]
extraCandies = 3

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result = []
        greatest = max(candies)
        for i in candies:
            if (i+extraCandies >= greatest):
                result.append(True)
            else:
                result.append(False)
        return result

print(Solution().kidsWithCandies(candies, extraCandies))