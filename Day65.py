import heapq

def connectSticks(sticks):

    heapq.heapify(sticks)

    total_cost = 0

    while len(sticks) > 1:

        first = heapq.heappop(sticks)
        second = heapq.heappop(sticks)

        cost = first + second

        total_cost += cost

        heapq.heappush(sticks, cost)

    return total_cost

sticks = [2, 4, 3]
print(connectSticks(sticks))

sticks = [1, 8, 3, 5]
print(connectSticks(sticks))