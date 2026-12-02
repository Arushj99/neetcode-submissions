class TimeMap:

    def __init__(self):
        #key - name, value - timestamp -> mood
        self.timeMap = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeMap[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if not self.timeMap[key]:
            return ""
        keys = list(self.timeMap[key].keys())
        l, r = 0, len(keys) - 1
        while l <= r:
            mid = (l + r)//2
            if keys[mid] <= timestamp:
                l = mid + 1
            else:
                r = mid - 1
        if r < 0:
            return ""
        return self.timeMap[key][keys[r]]
        
        
            
