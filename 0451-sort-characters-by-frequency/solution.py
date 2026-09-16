class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        string = ""
        for ch in s:
            freq[ch] = freq.get(ch,0)+1
        sorted_dict = dict(sorted(freq.items(),key = lambda item:item[1],reverse=True))
        for key,value in sorted_dict.items():
            string+=key*value
        return string
