def minimumPlatforms(arrival, departure):
    n = len(arrival)

    if n == 0:
        return 0

    arrival.sort()
    departure.sort()

    i = 0
    j = 0

    platforms = 0
    max_platforms = 0

    while i < n:

        if arrival[i] <= departure[j]:
            platforms += 1
            i += 1

            max_platforms = max(
                max_platforms, platforms
            )

        else:

            platforms -= 1
            j += 1

    return max_platforms

arrival = [900, 940, 950, 1100, 1500, 1800]
departure = [910, 1200, 1120, 1130, 1900, 2000]

print(minimumPlatforms(arrival, departure))