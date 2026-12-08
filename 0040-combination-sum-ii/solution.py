class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        current = []
        candidates.sort()
        def solve(start,remaining):
            if remaining == 0:
                result.append(current.copy())
                return 
            if remaining<0:
                return
            for i in range(start,len(candidates)):
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if remaining<candidates[i]:
                    break
                current.append(candidates[i])
                solve(i+1,remaining-candidates[i])
                current.pop()
        solve(0,target)
        return result
