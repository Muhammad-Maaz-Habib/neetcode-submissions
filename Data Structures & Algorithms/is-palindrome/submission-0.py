class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_string = ""
        
        for character in s:
            if 57 >= ord(character) >=48 or 90 >= ord(character) >=65 or 122 >= ord(character) >=97:
                new_string += character.lower()
        left = 0
        right = len(new_string)-1

        while left<=right:
            if new_string[left]!=new_string[right]:
                return False
            else:
                left+=1
                right-=1
        return True
        