class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        elements = set(nums)
        longest = 0
        for number in elements:
            if number - 1 not in elements:
                length = 0
                while number + length in elements:
                    length+=1
                if length > longest:
                    longest = length
        return longest

        