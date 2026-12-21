class Solution(object):
    def nextGreatestLetter(self, letters, target):

        lis = []
        target = ord(target)
        for i in letters:
            lis.append(ord(i))
        for i in lis:
            if i >target:
                return chr(i)
        return chr(lis[0])