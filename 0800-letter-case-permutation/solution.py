class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        result = []
        current = []
        def backtrack(index):
            if index == len(s):
                result.append("".join(current))
                return
            ch = s[index]
            if ch.isdigit():
                current.append(ch)
                backtrack(index+1)
                current.pop()
            else:
                current.append(ch.lower())
                backtrack(index+1)
                current.pop()
                current.append(ch.upper())
                backtrack(index+1)
                current.pop()
        backtrack(0)
        return result
        
