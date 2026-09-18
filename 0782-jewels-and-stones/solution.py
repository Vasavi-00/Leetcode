class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c = 0
        jewels_set = set(jewels)
        for stone in stones:
            if stone in jewels_set:
                c+=1
        return  c 
        
