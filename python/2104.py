class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0

        for i in range(n):
            curmin = nums[i]
            curmax = nums[i]
            for j in range(i + 1, n):
                if nums[j] > curmax:
                    curmax = nums[j]
                if nums[j] < curmin:
                    curmin = nums[j]

                res += curmax - curmin


        return res