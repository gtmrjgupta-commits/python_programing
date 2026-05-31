import pyperclip

text=input("Enter the text : ")
pyperclip.copy(text)
print("copied successfully")

pasted_text = pyperclip.past()
print ("The copied text is :",pasted_text)
