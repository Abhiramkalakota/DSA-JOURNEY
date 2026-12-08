class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        d={}
        a=[]
        count=0
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
            count+=1
        for i in range(1,count+1):
            if i not in d:
                a.append(i)
        return a

        