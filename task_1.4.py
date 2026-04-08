def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1
print(linear_search([3, 7, 1, 9, 4], 9))
print(linear_search([3, 7, 1, 9, 4], 99))