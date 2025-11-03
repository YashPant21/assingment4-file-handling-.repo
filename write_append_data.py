text_to_write = input("write your text here: ")
with open("sample.txt", 'w') as file:
       file.write(text_to_write + '')
print("Data successfully written to output . tx.")

additional_text = input("Enter additional text here: ")

with open('output.txt', 'a') as file:
    file.write(additional_text + '')
print("Data successfully append.")

print(" Final content of output.txt")
with open('output.txt', 'r') as file:
    content = file.read()
    print(content)
