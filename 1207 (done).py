arr = [-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        occured = dict()
        for i in arr:
            count = arr.count(i)
            occured[i] = count
        
        return len(list(occured.values())) == len(set(occured.values()))

print(Solution().uniqueOccurrences(arr))