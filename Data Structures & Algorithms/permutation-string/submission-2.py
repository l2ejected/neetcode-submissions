class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # idea - put s1 into frequency map
        # for i in range len(s2), if s2[i] in freq map, check i+1,
        # return true when freq map empty
        # return false when i = len(s2), freq mpa not empty
        freq_map = {}
        for s in s1:
            freq_map[s] = freq_map.get(s, 0) + 1
        i = 0
        while i < len(s2):
            iter_map = freq_map.copy()
            # print("i", i)
            for j in range(i, len(s2)):
                # print("j", j)
                if not iter_map:
                    # print("iter_map empty when s2 not ended")
                    return True
                c = s2[j]
                # print("before:", iter_map, c)
                if c in iter_map:
                    if iter_map[c] > 1:
                        iter_map[c] = iter_map[c] - 1
                    else:
                        iter_map.pop(c)
                    # print("after:", iter_map, c)
                else:
                    # print("c not in s1")
                    break
            if not iter_map:
                # print("iter_map empty after s2 ended")
                return True
            i = i+1
        return False