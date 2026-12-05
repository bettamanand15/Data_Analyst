import re

s1 = " My self my name is An "

# Define the regular expression pattern to search for
pattern = " An "
# Define the replacement string
replacement = " Anand "
# Use the sub function to replace the pattern with the replacement string
new_string = re.sub(pattern, replacement, s1)

# The new_string contains the original string with the pattern replaced by the replacement string
print(new_string)