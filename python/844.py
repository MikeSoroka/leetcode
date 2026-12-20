class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        ni = len(s)
        nj = len(t)

        i = 0
        j = 0

        while i < ni and j < nj:
            if s[i] != t[j]:
                if ni - i > nj - j:
                    ni, nj = nj, ni
                    i, j = j, i
                    s, t = t, s

            balance = 1
            while balance > 0:
                j += 1
                if j >= nj:
                    return False
                if t[j] == "#":
                    balance -= 1
                else:
                    balance += 1

        print(i, j)
        if i != ni or j != nj:
            return False
        return True
