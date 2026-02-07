class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l=0
        c=0
        s=0
        for i in range(len(arr)):
            s+=arr[i]
            if i-l==k:
                s-=arr[l]
                l+=1
            if i-l+1==k:
                if s/k>=threshold:
                    c+=1
                    
        return c
