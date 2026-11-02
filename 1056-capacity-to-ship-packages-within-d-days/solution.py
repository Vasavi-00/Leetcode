class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        while low<high:
            mid = (low+high)//2
            days_needed= 1
            load_capacity = 0
            for weight in weights:
                if load_capacity+weight>mid:
                    days_needed+=1
                    load_capacity = weight
                else:
                    load_capacity+=weight
            if days_needed>days:
                low = mid+1
            else:
                high = mid
        return low
