class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0 for i in range(len(nums))]
        if len(nums)<3:
            return max(nums)
        
        dp[0] = nums[0]
        dp[1] = max(nums[1],nums[0])

        for i in range (2, len(nums)):
            if dp[i-1]> nums[i]+dp[i-2]:
                dp[i] = dp[i-1]
            else:
                dp[i] = nums[i]+dp[i-2]
        
        return dp[len(nums)-1]

