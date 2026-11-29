class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        longest = 0 
        numSet = set(nums) #for speed
        for x in (numSet):
            if (x - 1) not in numSet: #if x is the first num of the seq
                length = 0
                while (x + length) in numSet: #while there is still an x+1
                    length +=1                #increasing x by 1 each time
                longest = max(length,longest) #compare with the last seq for max
        return longest # return the max
            

        









            


        
