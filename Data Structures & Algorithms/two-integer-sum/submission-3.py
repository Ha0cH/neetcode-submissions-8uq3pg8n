class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        di = {}
        for i in range(len(nums)):
            if nums[i] in di:
                return [di[nums[i]], i]

            di[target - nums[i]] = i
        