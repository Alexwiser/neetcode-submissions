class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        last = len(nums) - 1
        k = 0
        i = 0
        while i <= last:
            if nums[i] != val:
                k = k +1
                i = i + 1
            else:
                nums[i] = nums[last]
                last = last - 1
        return k