class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        right=len(num)-1
        count=0
        while num[right]=='0':
            count+=1
            right-=1
        if count==0:
            return num
        return num[:-count]