def permutations(lst):
    count = 0

    for i in range(len(lst)):
        for j in range(len(lst)):
            if i != j:
                print(lst[i] + lst[j])
                count += 1

    print("Total permutations:", count)

# Example
items = ["a", "b", "c"]
permutations(items)
