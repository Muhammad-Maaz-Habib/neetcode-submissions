class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #We need to create array of arrays
        # elemnt is number, 1 element is index
        #use enumerate
        array_of_arrays=[]
        for i, num in enumerate (nums):
            array_of_arrays.append([num,i])
        
        array_of_arrays.sort() #sort it based on first index

        left = 0
        right = len(array_of_arrays)-1 #2 pointer approach

        while left < right:
            total = array_of_arrays[left][0] + array_of_arrays[right][0]
            if total == target:
                a = array_of_arrays[left][1]
                b = array_of_arrays[right][1]
                return [min(a, b), max(a, b)]
            elif total < target:
                left = left + 1
            elif total > target:
                right = right - 1
        return [0,0]


    
        