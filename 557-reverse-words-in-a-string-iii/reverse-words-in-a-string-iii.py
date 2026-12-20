class Solution(object):
    def reverseWords(self, s):

        string = ''
        string1 = ''
        for i in range(len(s)):
            if s[i] != ' ':
                string += s[i]
            else:
                string1 += string[::-1] + ' '
                string =''
        string1 +=string[::-1]
        return string1