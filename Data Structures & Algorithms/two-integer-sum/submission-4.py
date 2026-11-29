class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ha={}
        for i,x in enumerate(nums):
            diff=target-x
            if diff in ha:
                return [ha[diff],i]
            ha[x]=i
        return []                