import os
import itertools

waypoints = ['r','o','y','g','b','v']
total_distance = 0

with open('day2part2-puzzle.txt','r', encoding="utf-8") as f:
    line = f.read()

# Arrange for longest distance
longest_distances = ['r', 'v', 'b', 'g', 'y','o']
new_waypoints = []

for longest_distance in longest_distances:
    for l in line:
        if l == longest_distance:
            new_waypoints.append(l)


# Find total_distance
start_index = 0

for l in new_waypoints:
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
