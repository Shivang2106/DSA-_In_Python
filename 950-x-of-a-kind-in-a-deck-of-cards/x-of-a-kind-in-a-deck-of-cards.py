class Solution(object):
    def hasGroupsSizeX(self, deck):

        if len(deck) < 2:
            return False

        arr = set(deck)
        lis = []
        for i in arr:
            num = deck.count(i)
            lis.append(num)

        result = lis[0]
        for i in range(1, len(lis)):
            a = result
            b = lis[i]

            while b != 0:
                a, b = b, a % b

            result = a

        return result >= 2