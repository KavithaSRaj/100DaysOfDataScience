"""Valid Parentheses (Problem 20): Given a string s containing
 just the characters '(', ')', '{', '}', '[' and ']', 
 determine if the input string is valid."""
 
def valid_parantheses(s):
     
     mapping = {')': '(', ']': '[','}': '{'}
     stack = []
     for char in s:
         if char in mapping:
             if not stack or stack.pop() != mapping[char]:
                 return False
         else:
            stack.append(char)
     return not stack

s = "([)]"
print(valid_parantheses(s))
             