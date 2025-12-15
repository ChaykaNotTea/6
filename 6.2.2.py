class Solution:
    def coinChange(self, coins: list[int], amount: int):
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0  # 0 монет для суммы 0
        for coin in coins:
            for i in range(coin, amount + 1):
                dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1

    def coinChange_alt(self, coins: list[int], amount: int):
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1