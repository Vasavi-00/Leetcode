class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        string = ""
        freq = {}
        for ch in t:
            freq[ch] = freq.get(ch,0)+1
        for ch in s:
            freq[ch] -= 1
        for ch in t:
            if freq[ch]!=0:
                return ch
                

        
