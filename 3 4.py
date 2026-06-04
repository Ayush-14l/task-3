def combinations(lst):
    count = 0

    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            print(lst[i] + lst[j])
            count += 1

    print("Total combinations:", count)

# Example
items = ["a", "b", "c"]
combinations(items)