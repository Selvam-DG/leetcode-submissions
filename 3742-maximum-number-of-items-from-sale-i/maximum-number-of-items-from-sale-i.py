class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        mx = max(f for f, p in items)
        mn = min(p for f, p in items)

        # Count frequency of each factor
        freq = [0] * (mx + 1)
        for f, p in items:
            freq[f] += 1

        # Count purchased + free items using sieve
        cnt = [0] * (mx + 1)
        for f in range(1, mx + 1):
            if freq[f]:
                for j in range(f, mx + 1, f):
                    cnt[f] += freq[j]

        # 0/1 Knapsack
        dp = [0] * (budget + 1)

        for f, p in items:
            for b in range(budget, p - 1, -1):
                dp[b] = max(dp[b], dp[b - p] + cnt[f])

        # Spend remaining budget on cheapest item
        return max(
            dp[b] + (budget - b) // mn
            for b in range(budget + 1)
        )