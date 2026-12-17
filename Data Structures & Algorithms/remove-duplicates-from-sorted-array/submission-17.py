class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k, i = 1, 1
        j = len(nums)

        while i < j:
            if nums[i] == nums[i - 1]:
                nums.pop(i)
                j -= 1
            else:
                i += 1
                k += 1

        return k


        