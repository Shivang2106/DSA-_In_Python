class Solution(object):
    def minDeletion(self, s, k):
        lis = []
        string = set(s)
        if len(string) <= k:
            return 0
        for i in string:
            lis.append(s.count(i))
        lis.sort()
        ans = 0
        for i in range(len(string) - k):
            ans += lis[i]
        return ans
