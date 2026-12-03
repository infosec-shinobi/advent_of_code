pattern = ["r","o","y","g","b","v"]
input_list = []
with open('input.txt') as f:
#with open('ex.txt') as f:
    for line in f:
        line = line.strip()
        input_list.append(line)

traveled = 0
previous = "r"

for line in input_list:
    print(line)
    for position in line:
        previous_index = pattern.index(previous)
        current_index = pattern.index(position)

        if previous_index == current_index:
            traveled += len(pattern)
        elif previous_index < current_index:
            traveled += current_index - previous_index
        else:
            traveled += (len(pattern) - previous_index) + current_index

        previous = position
    
    print(f"{line} - Total traveled: {traveled}")
    traveled = 0
    previous = "r"
