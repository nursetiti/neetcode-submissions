class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniqueCopy = set()
        hasDuplicate = False
        for i in nums:
            if i in uniqueCopy:
                hasDuplicate = not hasDuplicate
            if hasDuplicate == True:
                return hasDuplicate;
            uniqueCopy.add(i)
        return hasDuplicate
