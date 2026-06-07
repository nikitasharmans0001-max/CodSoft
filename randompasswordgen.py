import random
import string

print("-----------Random Password Generator----------")

caps=list(string.ascii_uppercase)
lowr=list(string.ascii_lowercase)
digits=[str(i) for i in range(10)]
special=['_','#','@','%','&','*','(',')','$']

all=caps+lowr+digits+special

password=""

length=int(input("Length of the Password: "))

for i in range(length):
    password+=random.choice(all)
    
print("Password is: ",password)