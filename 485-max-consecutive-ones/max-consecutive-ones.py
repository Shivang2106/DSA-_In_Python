class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        final_max = result = 0
        
        for num in nums:
            if num == 1:
                result += 1
                final_max = max(final_max, result)
            else:
                result = 0
        return final_max