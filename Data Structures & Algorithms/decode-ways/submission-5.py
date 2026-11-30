class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        memo = {n : 1}

        def dfs(i):
            if i in memo:
                return memo[i]
            ways = 0
            if 0 < int(s[i]) <= 9:
                ways += dfs(i+1)
            if i + 1 < n and (int(s[i]) == 1 or (int(s[i]) == 2 and int(s[i+1]) <= 6)):
                ways += dfs(i+2)
            memo[i] = ways
            return ways
        
        return dfs(0)

        
