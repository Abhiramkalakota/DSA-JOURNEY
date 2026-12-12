class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        s=sentence.split()
        print(s)
        count=0
        for i in range (len(s)-1):
            if s[i][-1]==s[i+1][0]:
                count+=1
            else:
                return False
        if s[-1][-1]==s[0][0]:
            count+=1
        if count == len(s):
            return True
        else:
            return False