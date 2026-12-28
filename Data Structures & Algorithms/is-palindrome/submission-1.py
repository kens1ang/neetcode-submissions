class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        os = ""
        for c in s:
            if c.isalnum():
                os += c.lower()
        rs = "".join(reversed(os))

        return os == rs