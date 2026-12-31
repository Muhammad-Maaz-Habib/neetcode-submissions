class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len (nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        dp=[0 for i in range(len(nums)-1)] #[2,9,8,3,6]
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])
        if len(nums)>=3:
            dp2=[0 for i in range(len(nums)-1)] #[9,8,3,6]
            dp2[0] = nums[1]
            dp2[1] = max(nums[1],nums[2])



        for i in range(2,len(nums)-1):

            if dp[i-1]>dp[i-2]+nums[i]:
                dp[i] = dp[i-1]
            else:
                dp[i] = dp[i-2]+nums[i]
        max1 = max(dp[-1],dp[-2])

        for i in range(3, len(nums)):
            j = i-1
            if dp2[j-1]>dp2[j-2]+nums[i]:
                dp2[j] = dp2[j-1]
            else:
                dp2[j] = dp2[j-2]+nums[i]
        max2 = max(dp2[-1],dp2[-2])
        return max(max1,max2)           
