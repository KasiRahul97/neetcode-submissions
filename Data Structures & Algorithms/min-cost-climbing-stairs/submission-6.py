class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
       
        '''n=len(cost)
        def solve(n):
            if n<=1:
                return 0
            return min(solve(n-1)+cost[n-1],solve(n-2)+cost[n-2])
        return solve(n)'''
        
        '''memo={}
        n=len(cost)
        def solve(n):
            if n<=1:
                return 0
            if n in memo:
                return memo[n]
            memo[n]=min(solve(n-1)+cost[n-1],solve(n-2)+cost[n-2])
            return memo[n]
        return solve(n)'''

        '''n=len(cost)
        dp=[0]*(n+1)
        dp[0]=dp[1]=0
        for i in range(2,n+1):
            dp[i]=min(dp[i-1]+cost[i-1],dp[i-2]+cost[i-2])
        return dp[n]'''   
        n=len(cost)
        if n<=1:
            return 0
        prev2,prev1=0,0
        for i in range(2,n+1):
            prev2,prev1=prev1,min(prev1+cost[i-1],prev2+cost[i-2])
        return prev1  