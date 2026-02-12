class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        n=len(s)
        new_str=""
        for i in range(0,n,k):
            if i==0:
                new_str+=s[i+k-1::-1]
            elif (i/2)%k==0:
                new_str+=s[i+k-1:i-1:-1]
            else:
                new_str+=s[i:i+k]
        return new_str        
                
        
