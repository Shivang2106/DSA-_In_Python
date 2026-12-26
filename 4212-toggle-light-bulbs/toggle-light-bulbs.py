class Solution(object):
    def toggleLightBulbs(self, bulbs):

        bulbs.sort()
        bulb = sorted(set(bulbs))
        lis = []

        for i in range(len(bulb)):
            count = bulbs.count(bulb[i])

            if count % 2 != 0:
                lis.append(bulb[i])

        return lis