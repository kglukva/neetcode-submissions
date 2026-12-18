class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for i in range(len(nums)):
            x = nums[i]
            if x * 2 == target and x in d:
                return[d[x], i]
            d[x] = i
            if target - x in d and d[target - x] != i:
                return [d[target - x], i]