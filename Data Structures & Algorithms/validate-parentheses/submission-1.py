class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == "(" or c == "{" or c == "[":
                stack.append(c)
            else:
                if stack == []:
                    return False
                popped = stack.pop()
                if c == ")" and popped != "(" or c == "]" and popped != "[" or c == "}" and popped != "{":
                    return False
        
        if stack == []:
            return True
        else:
            return False

        