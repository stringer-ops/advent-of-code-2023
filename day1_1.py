#Day1.1

import re

cali_doc_handler = open('day1.txt', 'r')
calibration_document = cali_doc_handler.read()

sum = 0
i = 0
for line in calibration_document.split('\n'):
	numbers = re.findall('1|2|3|4|5|6|7|8|9', line)
	if numbers:
		first = numbers[0]
		last = numbers[-1]
		number = int(first + last)
		print(f"Value in the line number {i}: {number}")
		sum += number
		i += 1

print(f"Sum of all values {sum}")

cali_doc_handler.close()