class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    #lessons to be learnt,by focusing on the 
        hashmap = {}

        for i, n in enumerate(nums):
            complement = target - n
            if complement in hashmap:
                return [hashmap[complement], i]
            else:
                hashmap[n] = i
        return []