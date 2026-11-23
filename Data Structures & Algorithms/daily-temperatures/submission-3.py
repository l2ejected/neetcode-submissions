class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for idx, temp in enumerate(temperatures):
            while stack:
                # keep check top of stack's temp, if < temp, break, else pop and compute results
                if temp > stack[-1][1]:
                    stackIdx, stackTemp = stack.pop()
                    res[stackIdx] = idx - stackIdx
                else:
                    break
            stack.append((idx, temp))
        return res