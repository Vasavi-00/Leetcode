class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [1]
        value = 1
        for i in range(1,rowIndex+1):
            value = value*(rowIndex-i+1)//(i)
            row.append(value)
        return row

        
