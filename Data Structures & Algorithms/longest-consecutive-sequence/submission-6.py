class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet=set(nums)
        res=0
        curr=0
        for n in numSet:
            if n-1 not in numSet:
                curr_num=n
                curr_len=1
                while curr_num+1 in numSet:
                    curr_len+=1
                    curr_num+=1
                res=max(res,curr_len)
        return res



        