class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = sorted(nums, reverse=True, key=abs)
        return abs(nums[0]*nums[1]) * 100000