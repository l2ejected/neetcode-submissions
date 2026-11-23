class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        res = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j = i + 1
            k = len(nums) - 1
            target = nums[i] * -1
            while j < k:
                left = nums[j] + nums[k]
                if left == target:
                    res.append([nums[i], nums[j], nums[k]])
                    j = j + 1
                    k = k - 1
                    while j < k and nums[j] == nums[j-1]:
                        j = j + 1
                elif left > target:
                    k = k - 1
                elif left < target:
                    j = j + 1
        return res