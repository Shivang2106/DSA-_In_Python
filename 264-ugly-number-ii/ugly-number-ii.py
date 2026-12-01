
class Solution(object):
    def nthUglyNumber(self, n):

        ans = [1]
        a = b = c = 0

        for i in range(1, n):
            a1 = ans[a] * 2
            b1 = ans[b] * 3
            c1 = ans[c] * 5

            min_num = min(a1, b1, c1)
            ans.append(min_num)

            if min_num == a1:
                a += 1
            if min_num == b1:
                b += 1
            if min_num == c1:
                c += 1

        return ans[-1]
