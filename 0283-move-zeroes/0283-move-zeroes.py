class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        read = 0
        write = 0
        n = len(nums)

        while read < n:
            if nums[read] != 0:
                nums[write] , nums[read] = nums[read], nums[write]
                write += 1
            
            read += 1
            
        