class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans = set()
        nums.sort()
        n = len(nums)
        for i in range(n):
            if i !=0 and nums[i] == nums[i-1]:
                continue
            seen = set()
            for j in range(i+1, n):
                if -(nums[i] + nums[j]) in seen:
                    ans.add((nums[i], -(nums[i] + nums[j]), nums[j]))
                seen.add(nums[j])
        return list(ans)