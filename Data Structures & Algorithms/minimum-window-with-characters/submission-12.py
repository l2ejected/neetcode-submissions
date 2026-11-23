class Solution:
    def minWindow(self, s1: str, s2: str) -> str:
        if not s1 or not s2 or len(s2) > len(s1):
            return ""
        s1Map, s2Map = {}, {}
        for s in s2:
            s2Map[s] = s2Map.get(s, 0) + 1
        l = 0
        have, need = 0, len(s2Map)
        start, end, minLen = 0, 0, float("infinity")
        for r in range(len(s1)):
            c = s1[r]
            s1Map[c] = s1Map.get(c, 0) + 1
            
            if c in s2Map and s1Map[c] == s2Map[c]:
                have = have+1
            
            # exits loop when moving l removes a char, so r can continue moving
            while have == need:
                currLen = (r - l - 1)
                if currLen < minLen:
                    start = l
                    end = r
                    minLen = currLen
                
                s1Map[s1[l]] -= 1
                if s1[l] in s2Map and s1Map[s1[l]] < s2Map[s1[l]]:
                    have = have-1
                l = l+1
        res = ""
        if minLen != float("infinity"):
            res = s1[start:end+1]
        return res
        
        
        
