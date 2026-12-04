class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        longest=1 if nums else 0
        cnt=1
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]+1:
                cnt+=1
            elif nums[i]==nums[i-1]:
                pass
            else:
                cnt=1
            longest=max(longest, cnt)
        return longest