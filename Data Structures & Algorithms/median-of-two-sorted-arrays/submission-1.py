class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        merged = []
        res = 0.0
        while nums1 and nums2:
            if nums1[0] <= nums2[0]:
                merged.append(nums1[0])
                nums1 = nums1[1:]
            else:
                merged.append(nums2[0])
                nums2 = nums2[1:]
        if nums1:
            for n in nums1:
                merged.append(n)
        else:
            for n in nums2:
                merged.append(n)
        if len(merged) % 2 == 0:
            first = (len(merged) / 2) - 1
            second = len(merged) / 2
            res = (merged[int(first)] + merged[int(second)]) / 2
        else:
            res = merged[len(merged) // 2]
        return res