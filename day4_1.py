import re

with open('day4.txt', 'r') as file:
    sum = 0
    for line in file:
        list_numbers = re.search('(?<=:).+', line).group().split('|')
        
        winning_numbers = list(map(int, re.findall('\d+', list_numbers[0])))
        
        current_numbers = list(map(int, re.findall('\d+', list_numbers[1])))
        
        multiplier = 0
        for number in current_numbers:
            if number in winning_numbers:
                if multiplier == 0:
                    multiplier = 1
                else:
                    multiplier *= 2
                    
        sum += multiplier
        
    print(f"The total points of the scratchards are {sum}")