from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        dup_elements = set()
        for i in range(len(nums)):
            if nums[i] in dup_elements:
                return True
            dup_elements.add(nums[i])

        return False
