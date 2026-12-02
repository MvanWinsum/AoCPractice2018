from collections import deque, Counter


with open('text_input.txt', 'rt') as file:
    input = list(file.read())


waypoint_order = deque(['r', 'o', 'y', 'g', 'b', 'v'])
farthest_order = ['r', 'v', 'b', 'g', 'y', 'o']

input_set = Counter(input)
print(input_set)
new_input = []

for order in farthest_order:
    new_input = new_input + [order for i in range(input_set[order])]

print(new_input)

total_steps = 0
next_steps = 0
previous_step = 'r'

for next_waypoint in new_input:
    print(f"Next waypoint: {next_waypoint} Current colour: {waypoint_order[0]} Steps taken: {next_steps}")
    if previous_step == next_waypoint:
        waypoint_order.rotate(-1)
        next_steps = 1
    else:
        next_steps = 0
    while waypoint_order[0] != next_waypoint:
        next_steps += 1
        waypoint_order.rotate(-1)
        print(f"Next colour: {waypoint_order[0]}")
    previous_step = next_waypoint
    total_steps += next_steps

print(total_steps)
