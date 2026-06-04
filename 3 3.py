def unique_list(lst):
    unique = []

    for item in lst:
        if item not in unique:
            unique.append(item)

    return unique

sample_list = [1, 2, 3, 3, 3, 3, 4, 5]

print(unique_list(sample_list))