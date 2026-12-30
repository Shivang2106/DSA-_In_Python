class Solution(object):
    def kthDistinct(self, arr, k):

        lis = []
        for i in range(len(arr)):
            count = arr.count(arr[i])
            if count == 1:
                lis.append(arr[i])
        if len(lis) < k:
            return ""
        return lis[k-1]

                