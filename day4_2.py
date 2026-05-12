import re

with open('day4.txt', 'r') as file:
    lines = file.readlines()

    total_scratchcards = dict()

    for line in lines:
        game_id = int(re.search('\d+(?=:)', line).group())
        total_scratchcards[game_id] = 1

    for line in lines:
        list_numbers = re.search('(?<=:).+', line).group().split('|')
        game_id = int(re.search('\d+(?=:)', line).group())
        
        winning_numbers = list(map(int, re.findall('\d+', list_numbers[0])))
        current_numbers = list(map(int, re.findall('\d+', list_numbers[1])))

        multiplier = total_scratchcards[game_id]
        number_counter = 0
        for number in current_numbers:
            if number in winning_numbers:
                number_counter += 1
        
        for i in range(number_counter):
            total_scratchcards[game_id + i + 1] += 1 * multiplier
                
    print(f"The total number of scratchcards is {sum(total_scratchcards.values())}")