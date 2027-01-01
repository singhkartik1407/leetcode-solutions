class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_a = {}
        for i in range (len(nums)):
            if target-nums[i] in nums_a:
                return [nums_a[target-nums[i]],i]
            nums_a[nums[i]] = i