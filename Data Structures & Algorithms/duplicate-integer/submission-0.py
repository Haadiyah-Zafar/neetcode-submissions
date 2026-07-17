class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        list_of_numbers =  {}
        for n in nums:
            if list_of_numbers.get(n) is None:
                list_of_numbers[n] =  1
            else:
                list_of_numbers[n] +=  1
        flag = False
        for n in nums:
            if list_of_numbers.get(n) >= 2:
                flag = True
                break
            else: 
                flag = False

        return flag
                     
            
       