class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        max1=0
        count=0
        for i in accounts:
            count=sum(i)
            if max1<count:
                max1=count
        return max1