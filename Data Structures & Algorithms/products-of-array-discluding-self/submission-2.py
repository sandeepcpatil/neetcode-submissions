class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res =[]
        for i in range(len(nums)):
            arr = nums[:i] + nums[i+1 :]
            product = 1
            for i in arr:
                product *= i
            res.append(product)
        return res
