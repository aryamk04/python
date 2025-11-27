# Ask the user to enter a file name
filename = input("Enter file name: ")
if '.' in filename:
    extension = filename.split('.')[-1]
    print("File extension is:", extension)
else:
    print("No extension found")
