wordcount = {}
with open("textfile.txt", 'r') as file:
    content = file.read().lower()
    words = content.split()
    for word in words:
        if word in wordcount:
            wordcount[word] += 1
        else:
            wordcount[word] = 1
for word in sorted(wordcount):
    print(word, ":", wordcount[word])