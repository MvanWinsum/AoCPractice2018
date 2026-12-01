from collections import Counter
import operator

with open('text_input.txt', 'rt') as file:
    input = [int(line.strip().replace("\n", "")) for line in file.readlines()]

set = Counter(input)
least_common = set.most_common(len(set))[-3:]
print(least_common)
print(least_common[0][0] * least_common[1][0] * least_common[2][0])