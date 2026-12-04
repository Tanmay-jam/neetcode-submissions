class Solution:
    def trap(self, height: List[int]) -> int:
        total=0
        left, right=0, 0
        leftmax, rightmax=[0]*len(height), [0]*len(height)
        for i in range(len(height)):
            left = max(left, height[i])
            leftmax[i]=left
        for j in range(len(height)-1, -1, -1):
            right = max(right, height[j])
            rightmax[j]=right
        for i in range(len(height)):
            total += min(leftmax[i], rightmax[i])-height[i]
        return total