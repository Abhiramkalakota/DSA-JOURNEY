class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split()
        print(s)
        d={}
        a=[]
        if len(s)==len(pattern):
            for i in range(len(pattern)):
                if pattern[i] not in d:
                    if s[i] in a:
                        return False
                    a.append(s[i])
                    d[pattern[i]]=s[i]
                else:
                    if s[i]!=d[pattern[i]]:
                        return False
            return True
        return False