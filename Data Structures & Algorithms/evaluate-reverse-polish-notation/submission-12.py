class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = set(['+','-','*','/'])
        actions = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: int(a / b),
        }
        stack = []
        for i in range(len(tokens)):
            if tokens[i] in ops:
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(actions[tokens[i]](a, b))
            else:
                stack.append(tokens[i])
        return int(stack[-1])