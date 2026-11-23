class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        ctr = 0
        if not nums:
            return 0
        else:
            for i in range(len(nums)):
                if nums[i] == val:
                    nums[i] = 101
                    ctr += 1
            nums.sort()
            print(nums)
            return len(nums) - ctr

