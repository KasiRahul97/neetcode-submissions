class Solution:
    def climbStairs(self, n: int) -> int:
        '''if n<=1:
            return 1
        return self.climbStairs(n-1)+self.climbStairs(n-2)'''

        memo={}
        def solve(n):
            if n<=1:
                return 1
            if n in memo:
                return memo[n]
            memo[n]=solve(n-1)+solve(n-2)
            return memo[n]
        return solve(n)
            