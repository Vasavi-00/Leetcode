class Solution:
    def readBinaryWatch(self, turnedOn: int) -> list[str]:
        hours = [1,2,4,8]
        minutes = [1,2,4,8,16,32]
        result = []
        def solve(index,count,hour,minute):
            if count == turnedOn:
                if hour<12 and minute<60:
                    result.append(f"{hour}:{minute:02d}")
                    return
            if index==10:
                return
            if hour>12 or minute>60:
                return
            if index<4:
                solve(index+1,count+1,hour+hours[index],minute)
            else:
                solve(index+1,count+1,hour,minute+minutes[index-4])
            solve(index+1,count,hour,minute)
        solve(0,0,0,0)
        return result
