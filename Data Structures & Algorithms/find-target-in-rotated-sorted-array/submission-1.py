class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r)//2
            if nums[mid] < nums[r]: 
                r = mid
            else:
                l = mid + 1
        pivot = l
        
        # both l and r are pivot so you have to use -1 not r for this condition
        if target >= nums[pivot] and target <= nums[-1]:
            l, r = pivot, len(nums) - 1
        else:
            l, r = 0, pivot - 1
        
        while l <= r:
            mid = (r + l)//2
            if target > nums[mid]:
                l = mid + 1
            elif target < nums[mid]:
                r = mid - 1
            else:
                return mid
        return -1
            

        
