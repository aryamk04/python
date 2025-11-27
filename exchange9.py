
text = input("Enter a word: ")
if len(text) <= 1:
    result = text
else:
    result = text[-1] + text[1:-1] + text[0]
print("Result:", result)
