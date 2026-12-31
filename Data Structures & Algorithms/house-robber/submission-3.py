class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return  0
        if len(nums)==1:
            return nums[0]
        rob1 = nums[0]
        rob2 = max(nums[1],nums[0])
        for i in range(2, len(nums)):
            if rob2>rob1+nums[i]:
                rob1 = rob2
            else:
                temp = rob2
                rob2 = rob1+nums[i]
                rob1 = temp
        return max(rob1,rob2)

