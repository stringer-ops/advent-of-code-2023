#Day2
import re

games = open('day2.txt', 'r').read()

bag = {
    "red":12,
    "green":13,
    "blue":14
}

sum = 0
for line in games.split('\n'):
    id = re.search('Game (\d+)', line)
    cubes = re.findall('(\d+) ([a-z]+)', line)

    if id and cubes:
        id = int(id.group(1))

        possible_game = True
        for combination in cubes:
            if combination[1] == 'red' and int(combination[0]) > bag['red']:
                possible_game = False
            if possible_game and combination[1] == 'green' and int(combination[0]) > bag['green']:
                possible_game = False
            if possible_game and combination[1] == 'blue' and int(combination[0]) > bag['blue']:
                possible_game = False
        
        if possible_game:
            print(f"Correct game ID: {id}")
            sum += id

print(f"Sum of IDs: {sum}")