class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # complement= 0
        # for i,num in enumerate(nums):
        #     complement=target-num
        #     for j in range(i+1,len(nums)):
        #         if nums[j]==complement:
        #             return [i,j]
        seen={}
        for i, num in enumerate(nums):
            if target - num in seen:
                return [seen[target-num], i]
            seen[num]= i
        


        