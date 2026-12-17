class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        di = {}
        for i, n in enumerate(nums):
            if n in di:
                return [di[n], i]
            
            di[target - n] = i
        