import math

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

print(f"\nPerfect squares with all even digits between {start} and {end}:\n")

for i in range(math.isqrt(start), math.isqrt(end) + 1):
    n = i * i
    if start <= n <= end and all(int(d) % 2 == 0 for d in str(n)):
        print(n)
