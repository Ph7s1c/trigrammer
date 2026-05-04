from math import gcd
import os

with open('code.txt') as file:
    code = file.read()

print(code)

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

bigrams = {}

for i in range(len(code)-1):
    bigram = code[i:i+2]
    if bigram in bigrams:
        bigrams[bigram] += 1
    else:
        bigrams[bigram] = 1

print("Bigram Frequencies:")
print(dict(sorted(bigrams.items(), key=lambda item: item[1], reverse=True)[:10]))
print()


yp_indices = []
for i in range(len(code)-1):
    bigram = code[i:i+2]
    if bigram == 'yp':
        yp_indices.append(i)

print("YP indices:")
print(yp_indices)
print()


diffs = []
for i in range(len(yp_indices)-1):
    diffs.append(yp_indices[i+1] - yp_indices[i])

print("YP diffs:")
print(diffs)
print()

print("YP diffs (gcd):")
print(gcd(*diffs))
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


diffs = []
for i in range(len(lja_indices)-1):
    diffs.append(lja_indices[i+1] - lja_indices[i])

difference_matrix = [[x - y for y in lja_indices] for x in lja_indices]
print("lja diffs:")
print(difference_matrix)
print()

print("lja diffs (gcd):")
print(gcd(*difference_matrix[4]))
print()

print("Guessing a GCD of 6")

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
print(subtraction_matrix)


second_characters = {}
for i in range(len(code)):
    char = code[i]
    if i % 6 == 1:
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

# print("TRYING EVERY POSSIBLE COMBINATION OF ODD AND EVEN SHIFTS 😂")
# print()
#
# for even_shift in range(26):
#     for odd_shift in range(26):
#         new_string = ""
#         for i, char in enumerate(code):
#             if i % 2 == 0:
#                 new_string += chr(((ord(char) - ord('a') + even_shift) % 26) + ord('a'))
#             else:
#                 new_string += chr(((ord(char) - ord('a') + odd_shift) % 26) + ord('a'))
#         print(new_string[:30])
#         print()

# ja_indices = []
# for i in range(len(code)-1):
#     bigram = code[i:i+2]
#     if bigram == 'ja':
#         ja_indices.append(i)
#
# print("JA indices:")
# print(ja_indices)
# print()
#
#
# diffs = []
# for i in range(len(ja_indices)-1):
#     diffs.append(ja_indices[i+1] - ja_indices[i])
#
# print("JA diffs:")
# print(diffs)
# print()
#
# print("JA diffs (gcd):")
# print(gcd(*diffs))
# print()
#
# fu_indices = []
# for i in range(len(code)-1):
#     bigram = code[i:i+2]
#     if bigram == 'fu':
#         fu_indices.append(i)
#
# print("fu indices:")
# print(fu_indices)
# print()
#
#
# diffs = []
# for i in range(len(fu_indices)-1):
#     diffs.append(fu_indices[i+1] - fu_indices[i])
#
# print("fu diffs:")
# print(diffs)
# print()
#
# print("fu diffs (gcd):")
# print(gcd(*diffs))
# print()


