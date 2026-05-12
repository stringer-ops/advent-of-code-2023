#Day3

def check_for_surrounding_symbols(coord_i, coord_j):
    surrounding_indexes = [(coord_i - 1, coord_j),
                           (coord_i + 1, coord_j),
                           (coord_i, coord_j + 1),
                           (coord_i, coord_j - 1),
                           (coord_i - 1, coord_j - 1),
                           (coord_i - 1, coord_j + 1),
                           (coord_i + 1, coord_j + 1),
                           (coord_i + 1, coord_j - 1)]
    
    for i, j in surrounding_indexes:
        if 0 <= i < len(matrix)and 0 <= j < len(matrix):
            if not matrix[i][j].isdigit() and matrix[i][j] != '.':
                return True
    return False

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
        if j + 1 < len(matrix[i]) and matrix[i][j].isdigit() and not matrix[i][j+1].isdigit():
            if check_for_surrounding_symbols(i, j):
                sum += int(matrix[i][j])
        if j + 2 < len(matrix[i]) and matrix[i][j].isdigit() and matrix[i][j+1].isdigit() and not matrix[i][j+2].isdigit():
            if check_for_surrounding_symbols(i, j) or check_for_surrounding_symbols(i, j + 1):
                sum += int(matrix[i][j] + matrix[i][j+1])
            if j + 2 < len(matrix[i]):
                j += 2
            else:
                break
        if j + 2 < len(matrix[i]) and matrix[i][j].isdigit() and matrix[i][j+1].isdigit() and matrix[i][j+2].isdigit():
            if check_for_surrounding_symbols(i, j) or check_for_surrounding_symbols(i, j+1) or (
                check_for_surrounding_symbols(i, j + 2)
            ):
                sum += int(matrix[i][j] + matrix[i][j+1] + matrix[i][j+2])
            if j + 3 < len(matrix[i]):
                j += 3
            else:
                break
        j += 1
    i += 1
                
print(f"The sum of all part numbers is {sum}")
