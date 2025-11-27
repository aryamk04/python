
text = input("Enter a word: ")
first_char = text[0]
result = first_char + text[1:].replace(first_char, '$')
print("Result:", result)
