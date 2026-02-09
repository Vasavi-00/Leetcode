class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=len(digits)
        i=0
        k=0
        while i<n:
            k+=digits[i]*(10**(n-i-1))
            i+=1
        k=k+1
        li=[]
        while k>0:
            p=k%10
            li+=[p]
            k=k//10
        return li[::-1]
        
