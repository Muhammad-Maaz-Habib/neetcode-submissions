class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest=0
        for num in numset:
            if num - 1 not in numset:
                flag = True
                length = 1
                count = 1
                while flag:
                    if num+count in numset:
                        count+=1
                        length+=1
                    else:
                        flag = False
                        if length > longest:
                            longest = length
        return longest
                


        

        
      

































              









        


            
            
        

        