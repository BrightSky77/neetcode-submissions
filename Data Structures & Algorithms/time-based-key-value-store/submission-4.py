class TimeMap:

    def __init__(self):
        self.kv_timestamp = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.kv_timestamp[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        value_sort = self.kv_timestamp.get(key,[])

        l,r = 0, len(value_sort)-1
        res = ""
        while l<=r:
            mid = (l+r)//2
            if value_sort[mid][0] <= timestamp:
                res = value_sort[mid][1]
                l = mid + 1
            else:
                r = mid - 1
        
        return res

        
