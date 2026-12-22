class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                three = [nums[i], nums[l], nums[r]]
                if three not in res and sum(three) == 0:
                    res.append(three)
                    r -= 1
                    l += 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif sum(three) > 0:
                    r -= 1
                else:
                    l += 1

        return res



