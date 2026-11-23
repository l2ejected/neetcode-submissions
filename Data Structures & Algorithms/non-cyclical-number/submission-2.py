class Solution:
    def isHappy(self, n: int) -> bool:
        results = set()
        if n == 1:
            return True
        while True:
            tmp = self.getDigitSum(n)
            if tmp == 1:
                return True
            if tmp in results:
                return False
            else:
                results.add(tmp)
            n = tmp

    def getDigitSum(self, num: int) -> int:
        res = 0
        while num >= 10:
            tmp = num % 10
            # print("[while] num:", num, "tmp:", tmp, "tmp^2:", tmp**2, "res:", res)
            res +=  (tmp % 10) ** 2
            num = num // 10
        # print("[after while] num:", num, "num^2:", num**2, "res:", res)
        res += num ** 2
        return res
        