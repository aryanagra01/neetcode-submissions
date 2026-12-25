class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        save = {}
        for i in nums:
            if i in save:
                return True
            else:
                save[i] = 1
        return False

        