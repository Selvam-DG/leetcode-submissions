class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        return self.sumOfSubarrayMax(nums) - self.sumOfSubarrayMin(nums)
        
    
    def sumOfSubarrayMin(self, nums):
        n = len(nums)
        stack = []
        result = 0

        for i in range(n +1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                mid = stack.pop()
                right = i
                left = stack[-1] if stack else -1
                count = (mid - left) * (right - mid) * nums[mid]
                result += count 
            stack.append(i)
        return result
    
    def sumOfSubarrayMax(self, nums):
        n = len(nums)
        stack = []
        result = 0
        for i in range(n+1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                mid = stack.pop()
                prev_max = stack[-1] if stack else -1
                next_max = i
                count = (mid - prev_max) * (next_max - mid) * nums[mid]
                result += count

            stack.append(i)

        return result

        