class Solution(object):
    def singleNumber(self, nums):
        n=len(nums)
        result=0
        for i in range(0,n):
            result=result^nums[i]
        return result
        
