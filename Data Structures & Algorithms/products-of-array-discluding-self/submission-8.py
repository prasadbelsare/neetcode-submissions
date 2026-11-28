class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        prod = 1
        for i in range(1, n):
            res[i] = prod * nums[i - 1]
            prod = res[i]
        prod = 1
        for i in range(n - 2, -1, -1):
            prod = prod * nums[i + 1]
            res[i] = res[i] * prod

        return res
