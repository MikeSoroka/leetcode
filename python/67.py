from itertools import zip_longest


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        reva = reversed(a)
        revb = reversed(b)
        carry = 0
        res = []
        for d1, d2 in zip_longest(reva, revb, fillvalue='0'):
            carry, nextbit = divmod(carry + int(d1) + int(d2), 2)
            res.append(str(nextbit))

        if int(carry):
            res.append(str(carry))

        return ''.join(reversed(res))
    