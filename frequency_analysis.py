from math import gcd

with open('code.txt') as file:
    code = file.read()

# print(code)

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

first_characters = {}
for i in range(len(code)):
    char = code[i]
    if i % 6 != 0:
        continue

    if char in first_characters:
        first_characters[char] += 1
    else:
        first_characters[char] = 1

print("Frequencies of first characters:")
first_characters_freqs = dict(sorted(first_characters.items(), key=lambda item: item[1], reverse=True)[:26])
print(first_characters_freqs)
print()

print("Relative Frequencies of first characters:")
total = sum(first_characters_freqs.values(), 0.0)
char_rel_freqs = {k: v / total for k, v in first_characters_freqs.items()}
pretty_print(char_rel_freqs)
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

print("Frequencies of second characters:")
print(dict(sorted(second_characters.items(), key=lambda item: item[1], reverse=True)[:26]))
second_characters_freqs = dict(sorted(second_characters.items(), key=lambda item: item[1], reverse=True)[:26])
print()

print("Relative Frequencies of second characters:")
total = sum(second_characters_freqs.values(), 0.0)
char_rel_freqs = {k: v / total for k, v in second_characters_freqs.items()}
pretty_print(char_rel_freqs)
print()

print("Guessing even character shift of 9")
print("Guessing odd character shift of -3 (or 23)")

new_string = ""
for i, char in enumerate(code):
    if i % 2 == 0:
        # Source: https://thepythoncode.com/article/implement-caesar-cipher-in-python
        shift = 9
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
    else:
        shift = 23
        new_string += chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
        
print(new_string)
print()

