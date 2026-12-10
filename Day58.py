def activitySelection(start, finish):
    n = len(start)

    activities = []

    for i in range(n):
        activities.append((start[i], finish[i], i))

    activities.sort(key=lambda x: x[1])

    count = 1
    last_finish = activities[0][1]

    selected = [activities[0][2]]

    for i in range(1, n):
        current_start = activities[i][0]
        current_finish = activities[i][1]

        if current_start >= last_finish:
            count += 1
            last_finish = current_finish
            selected.append(activities[i][2])

    return count, selected


start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]

count, selected = activitySelection(start, finish)

print("Maximum activities:", count)
print("Selected activity numbers:",
      [i + 1 for i in selected])