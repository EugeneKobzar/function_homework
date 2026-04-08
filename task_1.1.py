def get_max(numbers):
    max_num = numbers[0]
    for n in numbers:
        if n > max_num:
            max_num = n
    return max_num
my_list = [3, 7, 1, 9, 4]
print(get_max(my_list))