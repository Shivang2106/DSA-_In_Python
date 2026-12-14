class Solution(object):
    def isPerfectSquare(self, num):
        
        low = 0
        high = num
        while low <= high:
            mid=(low+high)//2
            sqr =mid * mid

            if sqr == num:
                return True
            elif sqr > num:
                high = mid-1
            else:
                low = mid+1
        return False
        
