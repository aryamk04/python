# Input two lists
a = list(map(int, input("List 1: ").split()))
b = list(map(int, input("List 2: ").split()))

print(f"Same length: {len(a)==len(b)}")
print(f"Same sum: {sum(a)==sum(b)}")
common = set(a) & set(b)
print(f"Common values: {common if common else 'None'}")
