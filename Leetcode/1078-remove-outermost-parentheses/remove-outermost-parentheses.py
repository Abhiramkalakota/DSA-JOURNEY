class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stack=[]
        l=[]
        for i in s:
            if i=='(':
                if len(stack)>0:
                    l.append(i)
                stack.append(i)
            else:
                stack.pop()
                if len(stack)>0:
                    l.append(i)
        return "".join(l)