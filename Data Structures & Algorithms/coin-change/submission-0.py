class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1]*(amount+1)
        dp[0] = 0 # no coin possible for amount 0
        temp = 0
        for i in range(1, amount+1):
            comparison_variable = float('inf')
            for coin in coins:
                if coin<=i:
                    temp = 1 + dp[i-coin]
                    if temp < comparison_variable:
                        comparison_variable = temp
                print(comparison_variable)
            dp[i] = comparison_variable
        if dp[amount] < float('inf'):
                return dp[amount]
        else:
                return -1
                
                    
                    



        
        