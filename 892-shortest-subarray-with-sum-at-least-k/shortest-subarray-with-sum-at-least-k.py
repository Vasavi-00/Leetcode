from collections import deque
class Solution:
    def shortestSubarray(self, nums: list[int], k: int) -> int:
        dq = deque()
        prefix = [0]
        result = float("inf")
        for num in nums:
            prefix.append(prefix[-1]+num)
        for j in range(len(prefix)):
            while dq and prefix[j]-prefix[dq[0]]>=k:
                result = min(result,j-dq.popleft())
            while dq and prefix[j]<=prefix[dq[-1]]:
                dq.pop()
            dq.append(j)
        return result if result!=float("inf") else -1


        