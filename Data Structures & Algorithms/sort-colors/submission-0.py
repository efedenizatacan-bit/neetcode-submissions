class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        drop = 0

        for i in range(3):
            for scout in range(len(nums)):
                if nums[scout] == i:
                    nums[scout], nums[drop] = nums[drop], nums[scout]
                    drop += 1



        