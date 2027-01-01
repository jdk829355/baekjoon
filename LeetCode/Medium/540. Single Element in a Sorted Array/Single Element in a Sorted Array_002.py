class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        nums_even = nums[::2]
        nums_odd = nums[1::2] + [-1]
        iseq = lambda i : nums_even[i] == nums_odd[i]

        left = 0
        right = len(nums)//2

        while left < right:
            mid = (left + right)//2

            if iseq(mid):
                left = mid + 1
            else:
                right = mid
        
        return nums[2*right]