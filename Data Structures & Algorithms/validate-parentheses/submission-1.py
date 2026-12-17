class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char == '(' or char == '[' or char =='{':
                stack.append(char)
            elif char == ')':
                if stack:
                    check = stack.pop()
                    if check != '(':
                        return False
                else:
                    return False
            elif char == ']':
                if stack:
                    check = stack.pop()
                    if check != '[':
                        return False
                else:
                    return False
            elif char == '}':
                if stack:
                    check = stack.pop()
                    if check != '{':
                        return False
                else:
                    return False

        if stack:
            return False
        
        return True
        