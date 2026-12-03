class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        result = []
        m = len(potions)
        for spell in spells:
            left = 0
            right = m
            while left<right:
                mid = (left+right)//2
                if potions[mid]*spell >= success:
                    right = mid
                else:
                    left = mid+1
            result.append(m-left)
        return result
