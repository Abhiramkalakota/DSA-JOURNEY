class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        a=[]
        max1=0
        for i in s:
            if i not in a :
                a.append(i)
                if len(a)>=max1:
                    max1=len(a)
            elif i in a:
                del a[:a.index(i)+1]
                a.append(i)
            #max1=max(max1,len(a))
        return max1


                

        

        