from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        cnote = Counter(ransomNote)
        cmagazine = Counter(magazine)

        # for char in cnote:
        #     if char not in cmagazine or cmagazine[char] < cnote[char]:
        #         return False

        return cnote <= cmagazine