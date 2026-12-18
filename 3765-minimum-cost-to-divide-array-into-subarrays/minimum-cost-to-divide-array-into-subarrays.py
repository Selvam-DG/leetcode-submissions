class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        dp = [float('inf')] * (n + 1)

        # Base case
        dp[n] = 0

        for l in range(n - 1, -1, -1):

            extra = k * (pc[n] - pc[l])

            for r in range(l, n):

                curr_cost = (
                    pn[r + 1] * (pc[r + 1] - pc[l])
                    + extra
                )

                dp[l] = min(
                    dp[l],
                    curr_cost + dp[r + 1]
                )

        return dp[0]