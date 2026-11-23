class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        max_len = 0
        l, r = 0, 1
        sub_str = s[l]
        while r < len(s):
            # print(sub_str, s[r])
            if sub_str.find(s[r]) != -1:
                l = sub_str.find(s[r]) + 1
                max_len = max(max_len, len(sub_str))
                sub_str = sub_str[l::]
            
            sub_str = sub_str + s[r]
            r = r+1
        # print(sub_str)
        return max(len(sub_str), max_len)
            