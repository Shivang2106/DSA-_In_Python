class Solution(object):
    def arrayChange(self, nums, operations):

        dic = {}

        for i, num in enumerate(nums):
            dic[num] = i

        for old, new in operations:
            index = dic[old]

            nums[index] = new

            dic[new] = index
            del dic[old]

        return nums