class Solution(object):
    def dominantIndex(self, nums):

        temp = nums[:]
        nums.sort()
        for i in range(len(temp)):
            if nums[-1] < 2*temp[i] and temp[i] != nums[-1]:
                return -1
            if temp[i] == nums[-1]:
                idx = i
        return idx
        