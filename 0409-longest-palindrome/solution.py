class Solution:
    def longestPalindrome(self, s: str) -> int:
        c = 0
        freq = {}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        has_odd_length = False    
        for val in freq.values():
            c+=(val//2)*2
            if val%2==1:
                has_odd_length=True
        if has_odd_length:
            c+=1
        return c    

            
            
    

        
