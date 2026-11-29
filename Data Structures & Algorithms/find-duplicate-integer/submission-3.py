class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        slow = fast = 0
        
        while True:
            slow = nums[slow] 
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow2 = 0

        while nums[slow] != nums[slow2]:
            slow2 = nums[slow2]
            slow = nums[slow]
        
        return nums[slow]

            

