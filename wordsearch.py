def checkword(word, wordlist):
    for i in range(1, len(word)):
        if word[:i] not in wordlist[i - 1]:
            return False
    return True


with open("dictionary.txt") as file:
    dictonary = file.readlines()

words = []
for i in range(16):
    words.append([])

with open("ia_dict.txt", 'w') as file:
    for i in dictonary:
        i = i.strip()
        if i[0] == 'I' or i[0] == 'A':
            words[len(i) - 1].append(i)


for wordlist in words:
    for word in wordlist:
        if checkword(word, words):
            print(word)
