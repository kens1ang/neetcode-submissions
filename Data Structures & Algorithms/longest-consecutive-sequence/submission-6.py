class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        snums = sorted(set(nums))
        count = 0
        longest = 0
        for i in range(1, len(snums)): 
            diff = snums[i] - snums[i - 1]
            if diff == 1:
                count += 1
                if count > longest:
                    longest = count
            else:
                count = 0
        return longest + 1