class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []
        current = []
        def solve(start):
            if len(current)==k:
                result.append(current.copy())
            for i in range(start,n+1):
                current.append(i)
                solve(i+1)
                current.pop()
        solve(1)
        return result
