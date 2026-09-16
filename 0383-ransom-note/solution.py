class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = {}
        for ch in ransomNote:
            freq[ch] = freq.get(ch,0)+1
        freq1 = {}
        for ch in magazine:
            freq1[ch] = freq1.get(ch,0)+1
        for ch in  ransomNote:
            if freq1.get(ch,0)<freq[ch]:
                return False
        return True      
