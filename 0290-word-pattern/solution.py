class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        s_to_t = {}
        t_to_s = {}
        if len(pattern)!=len(words):
            return False
        for i in range(len(pattern)):
            a = pattern[i]
            b = words[i]
            if a in s_to_t and s_to_t[a]!=b:
                return False
            if b in t_to_s and t_to_s[b]!=a:
                return False
            s_to_t[a] = b
            t_to_s[b] = a
        return True
