class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        # it iterates on seeing the end of the interval , it can range from 0 -n 
        # end of first interval could be in the first
        #[1,5],[2,6],[3,6],[4,6],[5,6], [6,6] ; goes have to check any so l(last interval) - f(first) = 6-1= 5 different numbers = 2,3,4,5,6 
#----------------------------------------------------------------

        #sort intervals by time
        intervals.sort(key=lambda x: x[0])
        merged = []
        cur = intervals[0]
        for next in intervals[1:]:
            # list[list[0]] is start
            # list[list[1]] is end
            if(next[0] <= cur[1]):
                cur[1] = max(cur[1] , next[1])
            else:  
                merged.append(cur)
                cur=next
        merged.append(cur)

        return merged