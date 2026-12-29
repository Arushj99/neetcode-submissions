class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums2, nums1
        length = len(A) + len(B)
        half = length//2

        if len(nums1) < len(nums2):
            A, B = nums1, nums2

        l, r = 0, len(A) - 1
        while True:
            i = (l + r)//2
            j = half - i - 2 

            leftA = A[i] if i >= 0 else float('-inf')
            rightA = A[i + 1] if i + 1 < len(A) else float('inf')
            leftB = B[j] if j >= 0 else float('-inf')
            rightB = B[j + 1] if j + 1 < len(B) else float('inf')

            if leftA > rightB:
                r = i - 1
            elif leftB > rightA:
                l = i + 1
            else:
                if length % 2 == 1:
                    return min(rightA, rightB)
                return (min(rightA, rightB) + max(leftA, leftB))/2
                


            