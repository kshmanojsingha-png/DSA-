def jobSequencing(jobs):
    # Sort jobs by profit in descending order
    jobs.sort(key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)

    slots = [False] * (max_deadline + 1)

    count = 0
    total_profit = 0

    for job in jobs:
        job_id, deadline, profit = job

        for j in range(min(deadline, max_deadline), 0, -1):

            if not slots[j]:
                slots[j] = True
                count += 1
                total_profit += profit
                break

    return [count, total_profit]

jobs = [
    ("A", 2, 100),
    ("B", 1, 19),
    ("C", 2, 27),
    ("D", 1, 25),
    ("E", 3, 15)
]

print(jobSequencing(jobs))