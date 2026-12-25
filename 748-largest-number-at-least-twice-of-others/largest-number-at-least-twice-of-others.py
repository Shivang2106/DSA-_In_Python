class Solution(object):
    def dominantIndex(self, nums):

        temp = nums[:]
        nums.sort()
        largest = nums[-1]
        for i in range(len(temp)):
            if largest < 2*temp[i] and temp[i] != largest:
                return -1
            if temp[i] == largest:
                idx = i
        return idx
        