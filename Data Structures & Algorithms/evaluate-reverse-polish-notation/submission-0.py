class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]
        for ch in tokens:
            if ch in operators:
                a = stack.pop()
                b = stack.pop()
                if ch == "+":
                    stack.append(a + b)
                if ch == "*":
                    stack.append(a * b)
                if ch == "-":
                    stack.append(b - a)
                if ch == "/":
                    stack.append(int(b / a))
            else:
                stack.append(int(ch))
        return stack.pop()

