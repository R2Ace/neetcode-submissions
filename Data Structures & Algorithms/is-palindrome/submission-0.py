class Solution:
    def isPalindrome(self, s: str) -> bool:

        str_copy = ""

        for ltr in s:
            if ltr.isalnum():
                cleanstr = ltr.lower()
                str_copy += cleanstr

        reverse_str = ""

        for i in range(len(str_copy) - 1, -1, -1):
            reverse_str += str_copy[i]

        if str_copy == reverse_str:
            return True 
        else:
            return False
