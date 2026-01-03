class Solution:
    
    def isPalindrome(self, x: int) -> bool: 
        p=0
        dup=x
        while(x!=0 and x>0):
          k=x%10
          p=p*10+k
          x=x//10
        if(dup==p):
            return True
        else :
            return False
    
