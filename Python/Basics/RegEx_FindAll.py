import re

pattern = r"\W"     # matches any not word character
text = "Hello, world!"
matches = re.findall(pattern,text)

print("Matches: ",matches)



s1 = " Micheal Jackson was a singer and know as ' King of Pop ' and known as ' Legend '  "

# Use the findall() function to find all occurrences of the "as" in the string
result = re.findall("as",s1)
# Print out the list of matched words
print(result)