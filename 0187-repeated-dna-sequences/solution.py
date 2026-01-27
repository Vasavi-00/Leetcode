class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        seen={}
        res=[]
        newres=[]
        for i in range(len(s)-9):
            sub=s[i:i+10]
            seen[sub]=seen.get(sub,0)+1
            if seen[sub]>1:
                res.append(sub)
        for j in range(len(res)):
            if  res[j] not in newres:
                newres.append(res[j])
        return newres        
obj=Solution()
s= "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
print(obj.findRepeatedDnaSequences(s))
