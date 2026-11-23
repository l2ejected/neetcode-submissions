class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for ptr1 in range(len(arr)-1):
            ptr2 = ptr1 + 1
            maximum = arr[ptr2]
            while ptr2 < len(arr):
                if maximum < arr[ptr2]:
                    maximum = arr[ptr2]
                ptr2 += 1
            arr[ptr1] = maximum
        arr[len(arr)-1] = -1

        return arr