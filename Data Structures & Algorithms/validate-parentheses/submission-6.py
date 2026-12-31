class Solution:
    def isValid(self, s: str) -> bool:
        dic = {")":"(","}":"{","]":"["}
        stack=[]
        for c in s:
            if c in dic:
                if len(stack) != 0 and dic[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c) 
        if len(stack) == 0:
            return True
        else:
            return False
                            

