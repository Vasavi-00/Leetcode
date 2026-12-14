class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        number = 0
        operator = "+"
        for i in range(len(s)):
            ch = s[i]
            if ch.isdigit():
                number = number*10+int(ch)
            if ch in "+-/*" or i==len(s)-1:
                if operator == "+":
                    stack.append(number)
                elif operator == "-":
                    stack.append(-number)
                elif operator == "*":
                    stack.append(stack.pop()*number)
                elif operator == "/":
                    stack.append(int(stack.pop()/number))
                operator = ch
                number = 0
        return sum(stack)