class Solution(object):
    def trimMean(self, arr):
        arr.sort()
        n = len(arr)
        i = n / 20
        return sum(arr[i : -i]) / float(n - 2 * i)
        