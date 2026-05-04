from math import gcd

with open('code.txt') as file:
    code = file.read()

chars = {}

for char in code: 
    if char in chars:
        chars[char] += 1
    else:
        chars[char] = 1

print("Character Frequencies:")
char_freqs = dict(sorted(chars.items(), key=lambda item: item[1], reverse=True)[:26])
print(char_freqs)
print()

def pretty_print(dict):
    print({k: float(f"{v:.5g}") if isinstance(v, float) else v for k, v in dict.items()})

print("Character Relative Frequencies:")
# Source - https://stackoverflow.com/a/30964597
# Posted by Martijn Pieters, modified by community. See post 'Timeline' for change history
# Retrieved 2026-05-04, License - CC BY-SA 3.0
total = sum(char_freqs.values(), 0.0)
char_rel_freqs = {k: v / total for k, v in char_freqs.items()}
pretty_print(char_rel_freqs)
print()

trigrams = {}

for i in range(len(code)-2):
    trigram = code[i:i+3]
    if trigram in trigrams:
        trigrams[trigram] += 1
    else:
        trigrams[trigram] = 1

print("Trigram Frequencies:")
print(dict(sorted(trigrams.items(), key=lambda item: item[1], reverse=True)[:10]))
print()

lja_indices = []
for i in range(len(code)-2):
    trigram = code[i:i+3]
    if trigram == 'lja':
        lja_indices.append(i)

print("lja indices:")
print(lja_indices)
print()

difference_matrix = [[x - y for y in lja_indices] for x in lja_indices]
print("lja diffs:")
print(difference_matrix)
print()

print("lja diffs (gcd):")
gcds = [gcd(*difference_matrix[i]) for i in range(len(difference_matrix))]
print(gcds)
print()

print("Guessing a GCD of 6")
print()

def rel_frequency_breakdown(index): 
    characters = {}
    for i in range(len(code)):
        char = code[i]
        if i % 6 != index:
            continue

        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1

    char_freqs = dict(sorted(characters.items(), key=lambda item: item[1], reverse=True)[:26])
    total = sum(char_freqs.values(), 0.0)
    char_rel_freqs = {k: v / total for k, v in char_freqs.items()}
    return char_rel_freqs

print("Relative Frequencies of first characters:")
first_characters = rel_frequency_breakdown(0)
pretty_print(first_characters)
print()


english_top_5 = ['e', 'a', 'o', 'i', 'u']
english_top_5_index = [ord(char) - ord('a') for char in english_top_5]
top_5_first_chars = [item[0] for item in char_rel_freqs.items()][:5]
top_5_first_chars_index = [ord(item[0]) - ord('a') for item in char_rel_freqs.items()][:5]
# result = [(x - y) % 26 for x, y in zip(top_5_first_chars_index, english_top_5_index)]
subtraction_matrix = [[(x - y) % 26 for y in english_top_5_index] for x in top_5_first_chars_index]   
print("Possible Shifts for the 1/6 character:")
print(subtraction_matrix)
print("Guessing a Shift of 1.")
print()


second_characters = {}
for i in range(len(code)):
    char = code[i]
    if i % 6 != 1:
        continue

    if char in second_characters:
        second_characters[char] += 1
    else:
        second_characters[char] = 1

print("Relative Frequencies of second characters:")
second_characters_freqs = dict(sorted(second_characters.items(), key=lambda item: item[1], reverse=True)[:26])
total = sum(second_characters_freqs.values(), 0.0)
char_rel_freqs = {k: v / total for k, v in second_characters_freqs.items()}
pretty_print(char_rel_freqs)
print()

new_string = ""
for i, char in enumerate(code):
    if i % 6 != 0:
        # Source: https://thepythoncode.com/article/implement-caesar-cipher-in-python
        shift = 1
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    elif i % 6 != 1:
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    elif i % 6 != 2:
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    elif i % 6 != 3:
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    elif i % 6 != 4:
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    elif i % 6 != 5:
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))

print(new_string)
print()

