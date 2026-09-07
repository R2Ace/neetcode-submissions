class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set() #use to keep track of values we've seen

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False
        