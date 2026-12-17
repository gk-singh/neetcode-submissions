class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        total_map = {}
        
        for num in nums:
            if num in total_map:
                if target - num == num:
                    indices = [i for i, x in enumerate(nums) if x == num]
                    return indices
                else:
                    continue
            total_map[num] = target - num

        for key, value in total_map.items():
            if value in total_map and key != value:
                indices = [nums.index(key), nums.index(value)]
                return indices

        return None