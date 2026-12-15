# Detect and Count Vowels from a Text File with Exception Handling
class EmptyFileError(Exception):
    pass

filename = input("Enter the text file name (e.g., sample.txt): ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    if not text.strip():
        raise EmptyFileError("The file contains no text.")

    vowels = "aeiou"
    vowel_counts = {v: 0 for v in vowels}
    total_vowels = 0

    for char in text.lower():
        if char in vowel_counts:
            vowel_counts[char] += 1
            total_vowels += 1

    print(f"\nTotal Vowels Found: {total_vowels}")
    for v, count in vowel_counts.items():
        print(f"'{v}': {count}")

except FileNotFoundError:
    print(f"Exception: The file '{filename}' was not found.")
except EmptyFileError as e:
    print(f"Exception: {e}")
