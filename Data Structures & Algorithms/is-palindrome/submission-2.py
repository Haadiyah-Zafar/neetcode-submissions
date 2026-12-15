class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
             first = s[left].lower() 
             second = s[right].lower()
             if  not first.isalnum():
              left +=1
             elif  not second.isalnum():
              right -= 1
             elif first != second:
                return False
             else:
                left += 1
                right  -= 1
        return True
        

        
        