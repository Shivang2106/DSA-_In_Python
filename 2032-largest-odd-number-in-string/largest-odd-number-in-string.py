class Solution(object):
    def largestOddNumber(self, num):
        
        temp = int(num)
        for i in range(len(num)):
            
            if temp%2 == 1:
                return str(temp)
            temp = temp//10
        
        return ""