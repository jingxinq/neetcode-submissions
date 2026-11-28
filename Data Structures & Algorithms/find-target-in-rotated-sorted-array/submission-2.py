class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1

        while l < r:
            mid = (l+r) // 2
            if nums[r] < nums[mid]:
                l = mid + 1
            else:
                r = mid
        
        min_idx = l
        if target > nums[-1]:
            l, r = 0, min_idx-1
        else:
            l, r = min_idx, n-1
        
        while l <= r:
            mid = (l+r) // 2
            if target == nums[mid]:
                return mid
            elif target > nums[mid]:
                l = mid + 1
            else:
                r = mid - 1 

        return -1
        