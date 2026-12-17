class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i, k = 0, 0
        j = len(nums)

        while i < j:
            if nums[i] == val:
                nums.pop(i)
                j -= 1
            else:
                i += 1
                k += 1

        return k
        