# day6
sentence = input("Enter a sentence: ")
count1 = 0
count2 = 0
for char in sentence:
    if char in "aeiouAEIOU":
       print(char, "is a vowel")
       count1 += 1
    elif char.isalpha():
       print(char, "is a consonant")
       count2 += 1
    else:
       pass
print("Number of vowels:", count1)
print("Number of consonants:", count2) 

phonebook = {}
phonebook["Sakshi"] = "1234567890"
phonebook["Rahul"] = "9876543210"
phonebook["Priya"] = "5555555555"
phonebook["Amit"] = "1111111111"
phonebook["Neha"] = "9999999999"
phonebook["Rohit"] = "2222222222"
phonebook["Anjali"] = "3333333333"
print("Phonebook:", phonebook)
print("Enter a name to search for:")
name = input()
if name in phonebook:
    print("Phone number of", name, "is:", phonebook[name])
else:
    print("Name not found in phonebook.")