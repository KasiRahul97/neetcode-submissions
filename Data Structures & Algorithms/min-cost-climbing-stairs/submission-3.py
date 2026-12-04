class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
       
        '''n=len(cost)
        def solve(n):
            if n<=1:
                return 0
            return min(solve(n-1)+cost[n-1],solve(n-2)+cost[n-2])
        return solve(n)'''
        memo={}
        n=len(cost)
        def solve(n):
            if n<=1:
                return 0
            if n in memo:
                return memo[n]
            memo[n]=min(solve(n-1)+cost[n-1],solve(n-2)+cost[n-2])
            return memo[n]
        return solve(n)
        