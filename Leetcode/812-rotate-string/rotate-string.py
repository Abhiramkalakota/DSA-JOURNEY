class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(goal)!= len(s):
            return False
        a=s+s
        return goal in a