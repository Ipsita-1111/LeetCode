class Solution(object):
    def isPalindrome(self, x):
        # Negative numbers cannot be palindromes
        if x < 0:
            return False

        original = x
        reversed_num = 0

        # Reverse the number
        while x > 0:
            digit = x % 10
            reversed_num = reversed_num * 10 + digit
            x = x // 10

        # Compare original and reversed number
        return original == reversed_num   