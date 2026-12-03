class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxF, l, length = 1, 0, 0
        seen = defaultdict(int)
        for r in range(0,len(s)):
            seen[s[r]] = seen[s[r]] + 1
            maxF = max(maxF, seen[s[r]])
        
            while (r - l + 1) - maxF > k:
                seen[s[l]] -= 1
                l += 1
            length = max(r - l + 1, length)
        return length
            

