class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        ready = []
        for i, [enq_time, proc_time] in enumerate(tasks):
            heapq.heappush(ready, [enq_time, proc_time, i])
        
        q = []
        t = 0
        res = []
        while ready or q:
            while ready and ready[0][0] <= t:
                enq_time, proc_time, index = heapq.heappop(ready)
                heapq.heappush(q, [proc_time, index])

            if q:
                proc_time, index = heapq.heappop(q)
                t += proc_time
                res.append(index)
            else:
                t = ready[0][0]

        return res

