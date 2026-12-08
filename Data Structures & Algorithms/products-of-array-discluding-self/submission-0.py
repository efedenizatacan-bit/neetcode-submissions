class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num = [1 for x in range(len(nums))]

        n = len(nums)
        pre = 1

        for i in range(n):
            num[i] *= pre
            pre *= nums[i]

        post = 1

        for i in range(len(nums)-1, -1, -1):
            num[i] *= post
            post *= nums[i]

        return num     