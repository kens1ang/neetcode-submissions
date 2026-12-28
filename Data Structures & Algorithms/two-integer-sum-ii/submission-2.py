class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            diff = numbers[i] + numbers[j]
            if diff == target:
                return [i + 1, j + 1]
            elif diff < target:
                i += 1
            else:
                j -= 1
        