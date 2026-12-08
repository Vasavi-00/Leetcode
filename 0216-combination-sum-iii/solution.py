class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        result = []
        current = []
        def solve(start,remaining):
            if remaining ==0 and len(current)==k:
                result.append(current.copy())
                return
            if len(current)==k:
                return
            for i in range(start,10):
                current.append(i)
                solve(i+1,remaining-i)
                current.pop()
        solve(1,n)
        return result
