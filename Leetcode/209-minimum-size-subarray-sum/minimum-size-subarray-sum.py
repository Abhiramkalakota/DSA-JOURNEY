class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        count = 0
        min1=len(nums)+1
        s=0
        for right in range(len(nums)):
            s+=nums[right]
            while s>=target:
                count=right-left+1
                s-=nums[left]
                left+=1
                min1=min(min1,count)
        if min1==len(nums)+1:
            return 0
        return min1

                

