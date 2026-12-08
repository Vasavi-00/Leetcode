class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return
        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        result = []
        current = []
        def solve(index):
            if len(digits)==index:
                result.append("".join(current))
                return
            letters = mapping[digits[index]]
            for ch in letters:
                current.append(ch)
                solve(index+1)
                current.pop()
        solve(0)
        return result

