#Day2
import re

games = open('day2.txt', 'r').read()

sum = 0
for line in games.split('\n'):
    id = re.search('Game (\d+)', line)
    cubes = re.findall('(\d+) ([a-z]+)', line)

    if cubes:
        id = int(id.group(1))

        game_power = 0
        top_red = 0
        top_green = 0
        top_blue = 0
        for combination in cubes:
            if combination[1] == 'red' and int(combination[0]) > top_red:
                top_red = int(combination[0])
            if combination[1] == 'green' and int(combination[0]) > top_green:
                top_green = int(combination[0])
            if combination[1] == 'blue' and int(combination[0]) > top_blue:
                top_blue = int(combination[0])
 
        game_power = top_red * top_green * top_blue
        print(f"Game {id}, power {game_power}: {top_red} red, {top_green} green, {top_blue} blue")
        sum += game_power

print(f"Sum of Game Powers: {sum}")