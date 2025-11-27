
names = ["Alice", "Amanda", "Mark", "Brian", "Sara"]
count = sum(name.lower().count('a') for name in names)
print("Total occurrences of 'a':", count)
