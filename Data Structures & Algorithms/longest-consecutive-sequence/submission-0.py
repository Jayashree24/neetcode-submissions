class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxl = 0
        nSet = set(nums)
        for n in nums:
            l = 1
            if n-1 not in nSet:
                nextN = l + n 
                while nextN in nSet:
                    l += 1
                    nextN = l+n
            maxl = max(maxl, l)
        return maxl
            

            
                

        
        