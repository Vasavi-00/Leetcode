class Solution:
    def reverse(self, x: int) -> int:
        neg = -1
        if x<0:
            neg = 1
            x=-1*x
        p = 0
        limit = 2147483647 if neg == 1 else 2147483648
        while x>0:
            k = x%10
            if p > limit // 10 or (p == limit // 10 and k > limit % 10):
                return 0
            p = p*10+k
            x = x//10
        if neg==1:
            p=-1*p
        return p

