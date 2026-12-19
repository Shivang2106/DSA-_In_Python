class Solution(object):
    def isPrefixString(self, s, words):

        result = ""
        for i in range(len(words)):
            result += words[i]

            if result == s:
                return True

        return False