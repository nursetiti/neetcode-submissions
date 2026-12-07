class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqueCopy = set()
        for i in nums:
            if i in uniqueCopy:
                return True
            uniqueCopy.add(i)
        return False
