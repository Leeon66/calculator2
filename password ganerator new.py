import random    #import random 
import string

print(" Password Generator ")

length = int(input("Enter password length: "))  

characters = string.digits + string.punctuation + string.ascii_letters

password = ""

for i in range(length):                          #using for loop to generate
    password += random.choice(characters)

print("Generated Password:", password)