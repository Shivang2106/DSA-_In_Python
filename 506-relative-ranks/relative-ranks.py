class Solution(object):
    def findRelativeRanks(self, score):
        temp = score[:]
        score.sort(reverse=True)
        rank = []

        for i in range(len(temp)):
            if temp[i] == score[0]:
                rank.append('Gold Medal')
            elif temp[i] == score[1]:
                rank.append('Silver Medal')
            elif temp[i] == score[2]:
                rank.append('Bronze Medal')
            else:
                rank.append(str(score.index(temp[i]) + 1))

        return rank