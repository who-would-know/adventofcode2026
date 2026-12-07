import os
import itertools

waypoints = ['r','o','y','g','b','v']
total_distance = 0

with open('day2part1-puzzle.txt','r', encoding="utf-8") as f:
    line = f.read()

start_index = 0

for l in line:
    count = 0
    while start_index < len(waypoints):
        if count != 0:
            if l == waypoints[start_index]:
                total_distance += count
                break
        start_index += 1
        count += 1
        if start_index == len(waypoints):
            start_index = 0

print(f'total_distance {total_distance}')
