flowerbed = [1,0,0,0,0,1]
n = 2

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                if i > 0:
                    if i<(len(flowerbed)-1):
                        if (flowerbed[i+1]==0 and flowerbed[i-1]==0):
                            print('placed 1 at ', i)
                            flowerbed[i]=1
                            n-=1
                    else:
                        if (flowerbed[i-1]==0):
                            print('placed 1 at ', i)
                            flowerbed[i]=1
                            n-=1
                else:
                    if len(flowerbed)==1:
                        print('placed 1 at ', i)
                        flowerbed[i]=1
                        n-=1
                    else:
                        if flowerbed[i+1]==0:
                            flowerbed[i]=1
                            print('placed 1 at ', i)
                            n-=1
            if n <= 0:
                return True
        return False

print(Solution().canPlaceFlowers(flowerbed, n))