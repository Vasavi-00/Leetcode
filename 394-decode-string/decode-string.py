class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current_string = ""
        number = 0
        def calc(s):
            nonlocal number
            nonlocal stack
            nonlocal current_string
            for ch in s:
                if ch.isdigit():
                    number = number*10+int(ch)
                elif ch=="[":
                    stack.append((current_string,number))
                    current_string = ""
                    number = 0
                elif ch=="]":
                    previous_string,k = stack.pop()
                    current_string = previous_string+current_string*k
                else:
                    current_string+=ch
            return current_string
        return calc(s)