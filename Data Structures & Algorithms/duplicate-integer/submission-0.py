class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new = []
        if len(nums) == 0:
           return False
        else:
             for i in range(len(nums)):
              if nums[i] not in new:
               new.append(nums[i])
              else:
                 return True
             return False 

          
