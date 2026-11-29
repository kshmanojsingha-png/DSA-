def checkInclusion(s1, s2):

    if len(s1) > len(s2):
        return False

    need = [0] * 26
    window = [0] * 26

    for char in s1:
        index = ord(char) - ord('a')
        need[index] += 1

    for i in range(len(s1)):
        index = ord(s2[i]) - ord('a')
        window[index] += 1

    if window == need:
        return True

    
    for right in range(len(s1), len(s2)):

        
        new_index = ord(s2[right]) - ord('a')
        window[new_index] += 1

        left_index = ord(s2[right - len(s1)]) - ord('a')
        window[left_index] -= 1
        
        if window == need:
            return True

    return False

print(checkInclusion("ab", "eidbaooo"))
print(checkInclusion("ab", "eidboaoo"))
print(checkInclusion("adc", "dcda"))