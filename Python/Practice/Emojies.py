message = input(">")

words = message.split(' ')
print(words) #(It divide the string)
emojis = {
    ":)" : "😊",
    ":(" : "🙁"
}

output = ' '
for word in words:
    output += emojis.get(word, word) + ' '
print(output)