class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        count = defaultdict(int)
        nums.sort()
        for n in nums:
            count[n] += 1

        for i, n in enumerate(nums):
            count[n] -= 1
            if i > 0 and nums[i] == nums[i-1]:
                continue
            for j in range(i+1, len(nums)):
                count[nums[j]] -= 1
                if j - 1 > i and nums[j] == nums[j - 1]:
                    continue
                s = n + nums[j]
                if count[-s] > 0:
                    res.append([n, nums[j], -s])
                
            for j in range(i+1, len(nums)):
                count[nums[j]] += 1

        return res


                

        