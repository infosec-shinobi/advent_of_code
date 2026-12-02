#with open('../../../input/2024/09/easy.txt') as f:
#with open('../../../input/2024/09/ex.txt') as f:
with open('../../../input/2024/09/input.txt') as f:
    for line in f:
        og_nums = list(line.strip())

disk_map = []
free_space = 0
count = 0
for index, item in enumerate(og_nums):
    for x in range(0,int(item)):
        if index%2 == 0:
            disk_map.append(count)
        else:
            disk_map.append(".")
            free_space += 1
    if index%2 == 0:
        count += 1

temp_disk_map = disk_map
new_disk_map = []

for x in range(0, len(disk_map)-free_space):
    if disk_map[x] != ".":
        new_disk_map.append(int(disk_map[x]))
    else:
        if free_space > 0:
            while True:
                temp = temp_disk_map[-1]
                if temp == ".":
                    temp_disk_map = temp_disk_map[:-1]
                else:
                    new_disk_map.append(int(temp))
                    free_space -= 1
                    temp_disk_map = temp_disk_map[:-1]
                    break

total = 0
for index, num in enumerate(new_disk_map):
    total += index*num

print(total)