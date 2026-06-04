def count_case_letters(text):
    upper_count = 0
    lower_count = 0

    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

    print("Upper case :", upper_count)
    print("Lower case :", lower_count)

# Example
count_case_letters("STatiStiCS")