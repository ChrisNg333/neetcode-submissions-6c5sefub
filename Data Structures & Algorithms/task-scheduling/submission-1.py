class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        heap = [-i for i in counts.values()]     # maxheap
        heapq.heapify(heap)

        time = 0
        remain = len(tasks)
        cooldown = deque()  # (task_left, ready_time)

        while remain > 0:
            time += 1
            if heap:        #if there task
                task = heapq.heappop(heap) + 1
                remain -= 1
                if task < 0:
                    cooldown.append((task, time + n))

            if cooldown and cooldown[0][1] == time:
                task,_ = cooldown.popleft()    
                heapq.heappush(heap, task)


        return time