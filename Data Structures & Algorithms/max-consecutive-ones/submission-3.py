class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        max_count = [0]
        for x in range(len(nums)):
            if nums[x] == 1:
                count +=1
                max_count.append(count)
            else:
                count = 0
        return max(max_count) 
            

        