#Day5
import re

with open('p5.txt', 'r') as file:
    garden_map = dict()
    for group in file.read().split('\n\n'):
        s = re.search('(?<=seeds:).+', group)
        if s:
            seeds = map(int, s.group().strip().split(' '))

            aux_seeds = []
            i = 1
            for seed in seeds:
                if i % 2 == 0:
                    aux_seeds.append((previous, seed + previous - 1))
                    i += 1
                else:
                    previous = seed
                    i += 1
            seeds = aux_seeds
        else:
            garden_util = group.split(' map:')
            map_list = []
            for convertion in garden_util[1].strip().split('\n'):
                map_list.append(tuple(map(int, convertion.split(' '))))
            garden_map[garden_util[0]] = map_list

