class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        for i in s:
            if i!="]":
                stack.append(i)
            else:
                a=""
                while stack and stack[-1]!="[":
                    a=stack.pop()+a
                stack.pop()
                num=""
                while stack and stack[-1].isdigit():
                    num=stack.pop()+num
                stack.append(int(num)*a)
        return "".join(stack)