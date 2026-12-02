class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        length = 0
        l = 0
        for r in range(0, len(s)):
            if s[r] in seen:
                if seen[s[r]] + 1 > l:
                    l = seen[s[r]] + 1
            length = max(length, r - l + 1)
            seen[s[r]] = r
        return length

        