class Solution(object):
    def minOperations(self, nums):

        num = set(nums)
        if len(num) == 1:
            return 0
        return 1