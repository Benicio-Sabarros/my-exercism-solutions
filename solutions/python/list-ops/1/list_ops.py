def append(list1, list2):
    length1 = length(list1)
    length2 = length(list2)
    new_list = [None] * (length1 + length2)
    for i in range(length1):
        new_list[i] = list1[i]

    for i in range(length2):
        new_list[length1 + i] = list2[i]

    return new_list 

def concat(lists):
    total_length = 0
    current_index = 0
    for list in lists:
        total_length += length(list)

    flattened_list = [None] * total_length

    for list in lists:
        for element in list:
            flattened_list[current_index] = element
            current_index += 1

    return flattened_list


def filter(function, list):
    num_matches = 0
    for element in list:
        if function(element):
            num_matches += 1

    filtered_list = [None] * num_matches
    current_index = 0

    for element in list:
        if function(element):
            filtered_list[current_index] = element
            current_index += 1

    return filtered_list

    
def length(list):
    counter = 0
    for item in list:
        counter += 1
    return counter


def map(function, list):
    mapped_list = [None] * length(list)
    for index, element in enumerate(list):
        mapped_list[index] = function(element)
    return mapped_list


def foldl(function, list, initial):
    accumulator = initial
    for i in range(length(list)):
        accumulator = function(accumulator, list[i])
    return accumulator


def foldr(function, list, initial):
    accumulator = initial
    for i in range(length(list) - 1, -1, -1):
        accumulator = function(accumulator, list[i])
    return accumulator


def reverse(list):
    length_of_list = length(list)
    reversed_list = [None] * length_of_list
    for i in range(length_of_list):
        reversed_list[length_of_list - i - 1] = list[i]

    return reversed_list
