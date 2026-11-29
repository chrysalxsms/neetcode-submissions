class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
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
                #print(f"{a} {tokens[i]} {b}")
                res = actions[tokens[i]](a, b)
                #print(res)
                stack.append(res)
            else:
                stack.append(tokens[i])
        return res