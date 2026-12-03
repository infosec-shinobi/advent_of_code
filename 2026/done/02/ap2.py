pattern = ["r","o","y","g","b","v"]
input_list = []
position_count = {}
with open('input.txt') as f:
#with open('ex2.txt') as f:
    for line in f:
        input_list.append(line.strip())
        for position in line.strip():
            if position in position_count:
                position_count[position] += 1
            else:
                position_count[position] = 1

traveled = 0
previous = "r"

for line in input_list:
    new_positions =""

    for position in reversed(pattern):
        num_of_positions = position_count.get(position, 0)

        for x in range(0, num_of_positions):
            if position != "r":
                new_positions =  "".join(new_positions) + position
            else:
                new_positions =  "".join("r") + new_positions

    for position in new_positions:
        previous_index = pattern.index(previous)
        current_index = pattern.index(position)
        cur_travel = abs(previous_index - current_index)

        if previous_index == current_index:
            traveled += len(pattern)
        elif previous_index < current_index:
            traveled += current_index - previous_index
        else:
            traveled += (len(pattern) - previous_index) + current_index

        previous = position
    
    print(f"{new_positions} - Total traveled: {traveled}")
    traveled = 0
    previous = "r"
