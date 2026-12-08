class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        if n==1:
            return "0"
        mid = 2**(n-1)-1
        if k<=mid:
            return self.findKthBit(n-1,k)
        elif k==mid+1:
            return "1"
        else:
            bit = self.findKthBit(n-1,2*mid+2-k)
            if bit == "0":
                return "1"
            else:
                return "0"

        
