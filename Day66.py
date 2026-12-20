import heapq


def huffman_codes(frequencies):

    if not frequencies:
        return {}

    heap = []
    counter = 0

    for char, freq in frequencies.items():
        node = (char, None, None)

        heapq.heappush(heap, (freq, counter, node))
        counter += 1

    while len(heap) > 1:

        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)

        merged_freq = freq1 + freq2
        parent = (None, left, right)

        heapq.heappush(
            heap,
            (merged_freq, counter, parent)
        )

        counter += 1

    codes = {}

    def generate_codes(node, code):

        char, left, right = node

        if left is None and right is None:
            codes[char] = code if code else "0"
            return

        if left is not None:
            generate_codes(left, code + "0")

        if right is not None:
            generate_codes(right, code + "1")

    root = heap[0][2]

    generate_codes(root, "")

    return codes


frequencies = {
    'A': 5,
    'B': 9,
    'C': 12,
    'D': 13,
    'E': 16,
    'F': 45
}

result = huffman_codes(frequencies)

for char, code in sorted(result.items()):
    print(char, ":", code)