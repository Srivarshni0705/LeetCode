class Solution(object):
    def twoSum(self, arr, target):
        hashmap = {}
        
        for i, num in enumerate(arr):
            needed = target - num
            
            if needed in hashmap:
                return [hashmap[needed], i]
            
            hashmap[num] = i
