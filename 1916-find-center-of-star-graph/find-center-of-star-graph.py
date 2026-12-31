class Solution(object):
    def findCenter(self, edges):

        num1 = edges[0][0]
        num2 = edges[0][1]
        j=0
        for i in range(1,len(edges)):
            while j <2:
                if edges[i][j] == num1:
                    return num1
                elif edges[i][j] == num2:
                    return num2
                j+=1