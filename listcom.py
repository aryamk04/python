
numbers = [-12, 4, 0, -5, 9, 11, -3]
positive_numbers = [num for num in numbers if num > 0]
print("Positive numbers:", positive_numbers)


n = 5
squares = [i**2 for i in range(1, n + 1)]
print("Squares from 1 to", n, ":", squares)


word = "american people"
vowels = [char for char in word if char.lower() in 'aeiou']
print("Vowels in the word:", vowels)



word = "hello"
ordinal_values = [ord(char) for char in word]
print("Ordinal values:", ordinal_values)
