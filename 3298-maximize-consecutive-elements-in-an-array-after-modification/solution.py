class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        answer = 0
        dp = {}
        for x in nums:
            old_x = dp.get(x,0)
            old_prev = dp.get(x-1,0)
            dp[x] = max(dp.get(x,0),old_prev+1)
            dp[x+1] = max(dp.get(x+1,0),old_x+1)
            answer = max(answer,dp[x],dp[x+1])
        return answer
