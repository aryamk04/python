input_str =input("enter a list of integers separeted by spaces:")
numbers=[int(x) for x in input_str.split()]
result =[num if num <= 100 else 'over' for num in numbers]
print("processed list:",result)