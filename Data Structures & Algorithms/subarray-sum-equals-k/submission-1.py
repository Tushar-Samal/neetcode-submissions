class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = defaultdict(int)
        count[0] = 1
        ans, total = 0, 0
        for x in nums:
            total += x
            ans += count[total - k]
            count[total] += 1
        return ans
