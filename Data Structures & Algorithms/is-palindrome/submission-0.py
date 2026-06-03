class Solution:
    def isPalindrome(self, s: str) -> bool:
        pali =""
        for char in s:
            if char.isalnum():
                pali += char
        lowerpali = pali.lower()
        if lowerpali == lowerpali[::-1]:
            return True
        else:
            return False

        