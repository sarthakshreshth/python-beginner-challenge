
word = input("Enter a word:")

frequency = {}

for ch in word:
    if ch in frequency:
        frequency[ch] = frequency[ch]+1
    else:
        frequency[ch] = 1 

for ch, count in frequency.items():
    print(ch, ':', count)