class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pr = 1
        zero_count = 0
        for i in range(len(nums)):
            x = nums[i]
            if x != 0:
                pr *= x
            else:
                zero_count += 1
        res = []
        for x in nums:
            if zero_count == 0:
                res.append(pr//x)
            elif zero_count == 1:
                if x == 0:
                    res.append(pr)
                else:
                    res.append(0)
            else:
                res.append(0)
        return res