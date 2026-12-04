class Solution:
    def climbStairs(self, n: int) -> int:
        '''if n<=1:
            return 1
        return self.climbStairs(n-1)+self.climbStairs(n-2)'''

        '''memo={}
        def solve(n):
            if n<=1:
                return 1
            if n in memo:
                return memo[n]
            memo[n]=solve(n-1)+solve(n-2)
            return memo[n]
        return solve(n)'''

        '''if n<=1:
            return 1
        dp=[0]*(n+1)
        dp[0]=1
        dp[1]=1
        for i in range(2,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]'''

        if n<=1:
            return 1
        prev1=prev2=1
        for i in range(2,n+1):
            prev2,prev1=prev1,prev1+prev2
        return prev1











            