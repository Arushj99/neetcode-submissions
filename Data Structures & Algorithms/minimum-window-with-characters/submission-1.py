class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        countT, window = Counter(t), defaultdict(int)
        l, have, need = 0, 0, len(countT)
        res, minLen = [0, 0], float('inf')
        for r in range(0, len(s)):
            if s[r] in countT:
                window[s[r]] += 1
                if window[s[r]] == countT[s[r]]:
                    have += 1
                while have == need:
                    if (r - l + 1) < minLen:
                        res = [l, r]
                        minLen = r - l + 1
                    if s[l] in countT:
                        window[s[l]] -= 1
                        if window[s[l]] < countT[s[l]]:
                            have -= 1
                            
                    l += 1
        l, r = res
        if minLen == float('inf'):
            return ""
        return s[l: r + 1] 
                    
                    
