import re

s1 = " Micheal Jackson was a singer and know as ' King of Pop ' and known as ' Legend '  "

# Use the split function to split the string by the "\s"
split_array = re.split("\s",s1)
# The split_array contains all the substrings, split by whitespace characters
print(split_array)