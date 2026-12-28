class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i, n in enumerate(nums):
            goal = target - n
            if goal in map:
                return [map[goal], i]
            else:
                map[n] = i 
        return
            
        
        