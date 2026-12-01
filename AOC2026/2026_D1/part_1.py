from collections import Counter

with open('text_input.txt', 'rt') as file:
    input = [int(line.strip().replace("\n", "")) for line in file.readlines()]

set = Counter(input)
most_common = set.most_common(3)
print(most_common)
print(most_common[0][0] * most_common[1][0] * most_common[2][0])