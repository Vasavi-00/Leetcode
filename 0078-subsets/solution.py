class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        current = []
        def solve(index):
            if index== len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            solve(index+1)
            current.pop()
            solve(index+1)
        solve(0)
        return result
        
