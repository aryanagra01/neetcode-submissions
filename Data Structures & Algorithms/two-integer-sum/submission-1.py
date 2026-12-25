class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        loc = {}
        for i, number in enumerate(nums):
            thing = target - number
            if thing in loc:
                return [loc[thing], i]
            loc[number] = i
        
