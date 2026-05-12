#Day3

#

def check_for_surrounding_plus_two_digits(coord_i, coord_j):
    surrounding_digits = 0
    coordinates = []
    surrounding_indexes = [(coord_i - 1, coord_j - 1),
                           (coord_i - 1, coord_j),
                           (coord_i - 1, coord_j + 1),
                           (coord_i, coord_j - 1),
                           (coord_i, coord_j + 1),
                           (coord_i + 1, coord_j - 1),
                           (coord_i + 1, coord_j),
                           (coord_i + 1, coord_j + 1)
                           ]
    prev_i = -1
    prev_j = -3
    for i, j in surrounding_indexes:
        if 0 <= i < len(matrix)and 0 <= j < len(matrix[i]):
            if matrix[i][j].isdigit() and (prev_i != i or (prev_j != j - 1 and (prev_j != j - 2 or not matrix[i][j-1].isdigit()))):
                surrounding_digits += 1
                prev_j = j
                prev_i = i
                coordinates.append((i, j))
                if surrounding_digits == 2:
                    return True, coordinates
    return False, []

def calculate_gear_ratio(coordinates):
    part_numbers = []
    for count in range(2):
        i = coordinates[count][0]
        j = coordinates[count][1]
        part_number_aux = matrix[i][j]
        right_surrounding_number = True
        left_surrounding_number = True
        aux = 1
        while aux < 3:
            if matrix[i][j - aux].isdigit() and right_surrounding_number:
                part_number_aux = f"{matrix[i][j - aux]}{part_number_aux}"
            else:
                right_surrounding_number = False
            if matrix[i][j + aux].isdigit() and left_surrounding_number:
                part_number_aux += matrix[i][j + aux]
            else:
                left_surrounding_number = False
            aux += 1
        part_numbers.append(int(part_number_aux))
    return part_numbers[0] * part_numbers[1]

with open('day3.txt', 'r') as file:
    matrix = []
    for line in file:
        row = []
        for character in line.strip():
            row.append(character)
        matrix.append(row)

sum = 0
i = 0
while i < len(matrix):
    j = 0
    while j < len(matrix[i]):
        if not matrix[i][j].isdigit() and matrix[i][j] != '.':
            flag, coordinates = check_for_surrounding_plus_two_digits(i, j)
            if flag:
                sum += calculate_gear_ratio(coordinates)
        j += 1
    i += 1
                
print(f"The sum of all part numbers is {sum}")
