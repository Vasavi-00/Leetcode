class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        c = 0
        s = s.strip()
        for i in range(len(s)-1,-1,-1):
            if s[i]==" ":
                break
            c+=1
        return c
