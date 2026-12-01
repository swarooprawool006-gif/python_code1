text = input("Enter a string: ").lower()

vowels = "aeiou"
unique_vowels = []

for character in text:
    if character in vowels and character not in unique_vowels:
        unique_vowels.append(character)

print("Unique vowels:", " ".join(unique_vowels))
