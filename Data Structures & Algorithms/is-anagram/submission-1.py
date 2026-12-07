class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # return sorted(s) == sorted(t)

        # stringS, stringT = {}, {}

        # for i in range(len(s)):
        #     stringS[s[i]] = stringS.get(s[i], 0) + 1
        #     stringT[t[i]] = stringT.get(t[i], 0) + 1
        # return stringS == stringT

        array = [0] * 26

        for i in range(len(s)):
            array[ord(s[i]) - ord('a')] += 1
            array[ord(t[i]) - ord('a')] -= 1
        
        for val in array:
            if val != 0:
                return False
        return True

        



