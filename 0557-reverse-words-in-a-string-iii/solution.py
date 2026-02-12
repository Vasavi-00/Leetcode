class Solution:
    def reverseWords(self, s: str) -> str:
        l=0
        new_str=""
        n=len(s)
        for r in range(n):
            if s[r]==" ":
                new_str+=s[l:r][::-1]+" "
                l=r+1
        new_str+=s[l:n][::-1]
        return new_str
