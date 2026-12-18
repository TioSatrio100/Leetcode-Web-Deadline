class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = []
        for x in nums1:
            i = nums2.index(x)
            result.append(next((y for y in nums2[i:] if y > x), -1))
        return result
