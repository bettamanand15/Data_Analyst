# Creating a Reusable Function

def emoji_converter(message):
    words = message.split(' ')      # It divide the string
    emojis = {
        ":)" : "😊",
        ":(" : "🙁"
    }

    output = ' '
    for word in words:
        output += emojis.get(word, word) + ' '

    return output


message = input(">")
print(emoji_converter(message))