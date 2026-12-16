def partitionLabels(s):

    last_occurrence = {}

    for i in range(len(s)):
        last_occurrence[s[i]] = i

    result = []
    start = 0
    end = 0

    for i in range(len(s)):
        end = max(end, last_occurrence[s[i]])

        if i == end:
            result.append(i - start + 1)
            start = i + 1

    return result


s = "ababcbacadefegdehijhklij"
print(partitionLabels(s))

s = "eccbbbbdec"
print(partitionLabels(s))

s = "abac"
print(partitionLabels(s))