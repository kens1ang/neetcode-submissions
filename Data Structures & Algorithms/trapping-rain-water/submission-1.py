class Solution:
    def trap(self, height: List[int]) -> int:
        # n = len(height)
        # maxL = [0] * n
        # maxR = [0] * n

        # maxL[0] = height[0]
        # for i in range(1, n):
        #     maxL[i] = max(maxL[i - 1], height[i])

        # maxR[n - 1] = height[n - 1]
        # for i in range(n - 2, -1, -1):
        #     maxR[i] = max(maxR[i + 1], height[i])

        # water = 0
        # for i in range(n): 
        #     cur = min(maxL[i], maxR[i]) - height[i]
        #     if cur > 0:
        #         water += cur
        # return water

        l, r = 0, len(height) - 1
        water = 0
        maxL = height[l]
        maxR = height[r]
        
        while l < r:
            if maxL < maxR:
                l += 1
                if height[l] > maxL:
                    maxL = height[l]
                water += maxL - height[l]
            else:
                r -= 1
                if height[r] > maxR:
                    maxR = height[r]
                water += maxR - height[r]
        return water

            
            

        

            


        
        
        
            
            
        