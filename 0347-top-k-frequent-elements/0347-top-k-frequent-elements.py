class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        results=[]

        d=defaultdict(int)

        for num in nums:
            d[num]+=1
        #sorted(iterable, *, key=None, reverse=False)
        ranked = sorted(d.items(), key = lambda x: x[1], reverse=True)

        for topk in range(k):
            results.append(ranked[topk][0])

        return results


        