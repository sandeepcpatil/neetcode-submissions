class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map_set = set()
        for num in nums:
            if num in map_set:
                return True
            map_set.add(num)
        return False
        