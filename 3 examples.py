Code 1: Using isupper() and islower()
text = "STatiStiCS"

upper = 0
lower = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Upper case:", upper)
print("Lower case:", lower)
Code 2: Using ASCII Values
text = "STatiStiCS"

upper = 0
lower = 0

for ch in text:
    if 'A' <= ch <= 'Z':
        upper += 1
    elif 'a' <= ch <= 'z':
        lower += 1

print("Upper case:", upper)
print("Lower case:", lower)
Code 3: Using List Comprehension
text = "STatiStiCS"

upper = len([ch for ch in text if ch.isupper()])
lower = len([ch for ch in text if ch.islower()])

print("Upper case:", upper)
print("Lower case:", lower)
Code 4: Using sum()
text = "STatiStiCS"

upper = sum(1 for ch in text if ch.isupper())
lower = sum(1 for ch in text if ch.islower())

print("Upper case:", upper)
print("Lower case:", lower)
Code 5: Using a Function
def count_case(text):
    upper = 0
    lower = 0

    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1

    return upper, lower

u, l = count_case("STatiStiCS")

print("Upper case:", u)
print("Lower case:", l)