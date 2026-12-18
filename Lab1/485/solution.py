class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        best = current = 0
        for n in nums:
            current = current + 1 if n == 1 else 0
            best = max(best, current)
        return best
