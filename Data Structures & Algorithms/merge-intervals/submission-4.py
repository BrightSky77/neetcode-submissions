class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        new_interval = [intervals[0]]
        for s,e in intervals[1:]:
            prev_s,prev_e = new_interval[-1]
            if s <= prev_e and e >= prev_e:
                new_interval[-1][1] = e
            elif s <= prev_e and e < prev_e:
                continue
            else:
                new_interval.append([s,e])
        return new_interval
            