import math

input_dict = {}
with open('input.txt') as f:
#with open('ex.txt') as f:
    for line in f:
        line = int(line.strip())
        if line in input_dict:
            input_dict[line] += 1
        else:
            input_dict[line] = 1

sorted_desc = dict(sorted(input_dict.items(), key=lambda item: item[1], reverse=True))
first_three = list(sorted_desc.keys())[:3]

print(math.prod(first_three))