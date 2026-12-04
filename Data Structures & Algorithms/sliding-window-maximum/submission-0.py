class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        l = 0
        output = []
        for r in range(0, len(nums)):
            
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)
            if (r - l + 1) >= k:
                output.append(nums[q[0]])
                if l == q[0]:
                    q.popleft()
                l += 1
        return output
            
