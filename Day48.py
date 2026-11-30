def findAnagrams(s, p):

    result = []

    if not p or len(p) > len(s):
        return result

    need = [0] * 26
    window = [0] * 26

    for char in p:
        index = ord(char) - ord('a')
        need[index] += 1

    for i in range(len(p)):
        index = ord(s[i]) - ord('a')
        window[index] += 1

    if window == need:
        result.append(0)

    for right in range(len(p), len(s)):

        new_index = ord(s[right]) - ord('a')
        window[new_index] += 1

        left_index = ord(s[right - len(p)]) - ord('a')
        window[left_index] -= 1

        if window == need:
            start_index = right - len(p) + 1
            result.append(start_index)

    return result


print(findAnagrams("cbaebabacd", "abc"))
print(findAnagrams("abab", "ab"))
print(findAnagrams("abcdef", "xyz"))