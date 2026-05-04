x = input()
trigrams = {}

for i in range(len(x)-2):
    trigram = x[i:i+3]
    if trigram in trigrams:
        trigrams[trigram] += 1
    else:
        trigrams[trigram] = 1

print(dict(sorted(trigrams.items(), key=lambda item: item[1], reverse=True)[:10]))
