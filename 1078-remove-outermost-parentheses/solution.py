class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        str = ""
        balance = 0
        for ch in s:
            if ch=='(':
                if balance > 0:
                    str+=ch
                balance +=1
            else:
                balance-=1
                if balance>0:
                    str+=ch
        return str
        
