class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        nums = [i for i in range(1,n+1)]
        fact = 1
        for i in range(1,n):
            fact*=i
        k-=1
        result = ""
        while nums:
            index = k//fact
            result+=str(nums[index])
            nums.pop(index)
            if not nums:
                break
            k%=fact
            fact//=len(nums)
        return result
    
