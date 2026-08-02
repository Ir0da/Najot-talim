def count_vowels_and_consonants(text: str) -> dict:
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in text:

        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return {"unli": vowel_count, "undosh": consonant_count}

if __name__ == "__main__":
    print(count_vowels_and_consonants("Salom Dunyo!"))