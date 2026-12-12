class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password)>=8:
            up=0
            low=0
            num=0
            special=0
            prev=""
            for i in range(len(password)):
                if password[i].isupper():
                    up+=1
                elif password[i].islower():
                    low+=1
                elif password[i].isdigit():
                    num+=1
                elif not password[i].isalnum():
                    special+=1
                if i<len(password)-1:
                    if password[i]==password[i+1]:
                        return False
            if up and low and num and special:
                return True
        return False