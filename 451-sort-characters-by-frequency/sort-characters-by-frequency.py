class Solution:
    def frequencySort(self, s: str) -> str:
        count = {}
        for ch in s:
            if ch in count:
                count[ch] += 1
            else:
                count[ch] = 1
        
        chars = sorted(count, key = lambda ch : count[ch], reverse = True)
        ans = []
        for ch in chars:
            ans.append(ch * count[ch])
        
        return "".join(ans)
        