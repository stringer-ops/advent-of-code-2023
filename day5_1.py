#Day5
import re

with open('day5.txt', 'r') as file:
    garden_map = dict()
    for group in file.read().split('\n\n'):
        s = re.search('(?<=seeds:).+', group)
        if s:
            seeds = map(int, s.group().strip().split(' '))
        else:
            garden_util = group.split(' map:')
            map_list = []
            for convertion in garden_util[1].strip().split('\n'):
                map_list.append(tuple(map(int, convertion.split(' '))))
            garden_map[garden_util[0]] = map_list
 
location_numbers = []  
for seed in seeds:
    next_episode = seed
    for key in garden_map:
        for map in garden_map[key]:
            if map[1] <= next_episode <= map[1] + map[2] - 1:
                next_episode = map[0] + next_episode - map[1]
                break
    location_numbers.append(next_episode)
print(f"The lowest location number calculated is {min(location_numbers)}")
