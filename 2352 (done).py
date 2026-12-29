grid = [[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        counter = 0
        for i in range(len(grid)):
            tempList = []
            for j in range(len(grid)):
                tempList.append(grid[j][i])
            print(tempList)
            print(tempList in grid)
            counter += grid.count(tempList)
        return counter

print(Solution().equalPairs(grid))