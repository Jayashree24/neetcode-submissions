class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hmap = {}
        for idx, num in enumerate(numbers):
            comp = target - num
            if comp not in hmap:
                hmap[num] = idx + 1
            else:
                return [hmap[comp], idx + 1]
        return []

        