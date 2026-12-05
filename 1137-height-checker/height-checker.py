class Solution(object):
    def heightChecker(self, heights):

        count = 0
        expt = sorted(heights)
        for i in range(len(heights)):
            if heights[i] != expt[i]:
                count += 1
        return count