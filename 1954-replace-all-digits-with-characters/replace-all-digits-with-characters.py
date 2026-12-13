class Solution(object):
    def replaceDigits(self, s):

        s = list(s)
        for i in range(len(s)):
            if i%2 != 0:
                a = chr(ord(s[i-1]) + int(s[i]))
                s[i] =a
        return ''.join(s)