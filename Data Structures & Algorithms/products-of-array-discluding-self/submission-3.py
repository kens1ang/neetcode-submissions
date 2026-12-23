class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res = []
        # temp = 0
        # i = 0
        # while i <= len(nums) - 1:
        #     prod = 1
        #     temp = nums.pop(i)
        #     for num in nums:
        #         prod *= num
        #     res.append(prod)
        #     nums.insert(i, temp)
        #     i += 1
        # return res

        # res = []
        # for i in range(len(nums)):
        #     prod_left, prod_right = 1, 1
        #     left = nums[:i]
        #     right = nums[i + 1:]
        #     for val in left:
        #         prod_left *= val

        #     for val in right:
        #         prod_right *= val

        #     res.append(prod_left * prod_right)
        # return res

        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt += 1
        if zero_cnt > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt: res[i] = 0 if c else prod
            else: res[i] = prod // c
        return res
                
                
        

        

                
