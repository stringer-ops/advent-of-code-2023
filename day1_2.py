#Day1.2

import re

def assign_number(num):
    match num:
        case 'one' | '1':
            return '1'
        case 'two' | '2':
            return '2'
        case 'three' | '3':
            return '3'
        case 'four' | '4':
            return '4'
        case 'five' | '5':
            return '5'
        case 'six' | '6':
            return '6'
        case 'seven' | '7':
            return '7'
        case 'eight' | '8':
            return '8'
        case 'nine' | '9':
            return '9'

cali_doc_handler = open('day1.txt', 'r')
calibration_document = cali_doc_handler.read()

i = 0
sum = 0
for line in calibration_document.split('\n'):
    spelled = re.findall('(?=(one|two|three|four|five|six|seven|eight|nine|1|2|3|4|5|6|7|8|9))', line)
    if spelled:
        first = assign_number(spelled[0])
        last = assign_number(spelled[-1])
        number = int(first + last)
        print(f"Value in the line number {i}: {number}")
        sum += number
        i += 1

print(f"Sum of all values {sum}")

cali_doc_handler.close()