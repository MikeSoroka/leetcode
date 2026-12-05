class Solution:
    def resultingString(self, s: str) -> str:
        def isCons(char1, char2):
            return (abs(ord(char1) - ord(char2)) == 1) or (
                        char1 in ('a', 'z') and char2 in ('a', 'z') and char1 != char2)

        stack = []
        for c in s:
            if stack and isCons(stack[-1], c):
                stack.pop()
            else:
                stack.append(c)

        return ''.join(stack)