class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d={}
        a=[]
        for i in range(len(s)):
            if s[i] not in d:
                if t[i] in a:
                    return False
                d[s[i]]=t[i]
                a.append(t[i])
            if d[s[i]]!=t[i]:
                return False
        return True

