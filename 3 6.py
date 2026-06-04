def count_vowels_consonants(word):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in word:
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    print("Count of vowel is =", vowel_count)
    print("Count of consonant is =", consonant_count)

# Example
count_vowels_consonants("statistics")