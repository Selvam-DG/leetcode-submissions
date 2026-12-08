class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum = 0
        total_sum = 0
        for num in nums:
            total_sum += num
        
        ans = 0
        diff = float('inf')
        for i in range(n):
            prefix_sum += nums[i]
            if i == n-1:
                new_diff = prefix_sum // n
            else:
                new_diff = abs(prefix_sum // (i+1) - (total_sum-prefix_sum)//(n-i-1))
            if new_diff < diff:
                diff = new_diff
                ans = i
            
        return ans
