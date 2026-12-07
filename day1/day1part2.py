import os

id_list = []
id_count = {}

with open('day1part1-puzzle.txt', 'r', encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line in id_list:
            id_count[line] = id_count.get(line, 0) + 1
        else:
            id_list.append(line)
            id_count[line] = 1

sorted_ids = sorted(id_count.items(), key=lambda item: item[1])
print(int(sorted_ids[0][0]) * int(sorted_ids[1][0]) * int(sorted_ids[2][0]))