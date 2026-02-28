text = input("Enter text to save: ")

with open("sample.txt", "w") as file:
     content = file.write(text)
print("Text saved succesfully!")

with open("sample.txt", "r") as file:
    content = file.read()
    print("File Content:", content)