class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        dp = [0] * (n + 1)

        # Mark illumination ranges
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                dp[left] += 1
                dp[right + 1] -= 1

        # Calculate illumination using prefix sum
        for i in range(1, n):
            dp[i] += dp[i - 1]

        # Greedily install additional bulbs
        count = 0
        i = 0

        while i < n:
            if dp[i] == 0:
                count += 1
                i += 3
            else:
                i += 1

        return count