class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)
        while low<high:
            mid = (low+high)//2
            days_needed = 1
            load_capacity = 0
            for weigh in weights:
                if load_capacity+weigh>mid:
                    days_needed += 1
                    load_capacity = weigh
                else:
                    load_capacity+=weigh
            if days_needed>days:
                low = mid+1
            else:
                high = mid
        return low
