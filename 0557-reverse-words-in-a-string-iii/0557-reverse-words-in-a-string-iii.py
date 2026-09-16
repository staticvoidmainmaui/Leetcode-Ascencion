class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        words = s.split()
        words2 = []
        for word in words:
            words2.append(word[::-1])
        
        result = " ".join(words2)
        return result
        