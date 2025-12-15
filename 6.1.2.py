class Solution:
    def climbStairs(self, n: int):
        if n <= 2:
            return n
        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]

    def climbStairs_optimized(self, n: int):
        if n <= 2:
            return n
        prev, curr = 1, 2
        for i in range(3, n + 1):
            prev, curr = curr, prev + curr
        return curr