class Solution:
    def reverseVowels(self, s: str) -> str:
        li = list(s)
        l = 0
        r = len(li)-1
        while l<r:
            while l<r and li[l].lower() not in "aeiou":
                l+=1
            while l<r and li[r].lower() not in "aeiou":
                r-=1
            li[l],li[r] = li[r],li[l]
            l+=1
            r-=1
        return ''.join(li)
