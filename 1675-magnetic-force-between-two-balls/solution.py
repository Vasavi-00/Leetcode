class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        def canplace(distance):
            last_position = position[0]
            count = 1
            for i in range(1,len(position)):
                if position[i]-last_position>=distance:
                    last_position = position[i]
                    count+=1
                if count>=m:
                    return True
            return False
        low = 1
        high = position[-1]-position[0]
        while low<=high:
            mid = (low+high)//2
            if canplace(mid):
                ans = mid
                low = mid+1
            else:
                high = mid-1
        return ans

