class Solution:
    def isValidSudoku(self, arr: list[list[str]]) -> bool:
        arr1 = []
        for i in range(0,9,3):
            l1 = []
            l2 = []
            l3 = []
            for k in range(0,3):
                for j in range(0,3):
                    if arr[i+k][j].isdigit():
                        l1.append(arr[i+k][j])
                    if arr[i+k][j+3].isdigit():
                        l2.append(arr[i+k][j+3])
                    if arr[i+k][j+6].isdigit():
                        l3.append(arr[i+k][j+6])
            arr1.append(l1)
            arr1.append(l2)
            arr1.append(l3)
        arr2 = []
        for i in range(9):
            l = []
            for j in range(9):
                l.append(arr[j][i])
            arr2.append(l)
        for i in range(9):
            for val in arr[i]:
                if val.isdigit() and arr[i].count(val)>1:
                    return False
            for val in arr2[i]:
                if val.isdigit() and arr2[i].count(val)>1:
                    return False
            for val in arr1[i]:
                if val.isdigit() and arr1[i].count(val)>1:
                    return False
        return True