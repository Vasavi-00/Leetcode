class RangeFreqQuery:

    def __init__(self, arr: list[int]):
        self.mp = defaultdict(list)
        for i in range(len(arr)):
            self.mp[arr[i]].append(i)

    def query(self, left: int, right: int, value: int) -> int:
        indices = self.mp[value]
        l = bisect_left(indices,left)
        r = bisect_right(indices,right)
        return r-l
        


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)
