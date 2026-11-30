from functools import lru_cache
class Solution:
    def climbStairs(self, n: int) -> int:
        # memo = {}
        # def dfs(n):
        #     if n == 0 or n == 1:
        #         return 1
        #     if n in memo:
        #         return memo[n]
        #     else:
        #         memo[n] = dfs(n-1) + dfs(n-2)
        #     return memo[n]
        # return dfs(n)

        if n < 2:
            return 1
        dp = [0]*(n+1)
        dp[0] = dp[1] = 1
        for i in range(2, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
