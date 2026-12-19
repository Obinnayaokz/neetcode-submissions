class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}

        for i in range(len(nums)):
            count[nums[i]] = i

        print(count)

        for i in range(len(nums)):
            c = target - nums[i]
            if c in count and count[c] != i:
                return[min(i, count[c]), max(i, count[c])]
        return
        