import string
import random

# asking for length
password_length = int(input("Enter how long you want your password: "))

#characters
letter_lowercase = string.ascii_lowercase
letter_uppercase = string.ascii_uppercase
number = string.digits
symbols = string.punctuation

#all possible character
password_pool = letter_lowercase + letter_uppercase + number + symbols

#empty string
password = random.choice(letter_lowercase) + random.choice(letter_uppercase) + random.choice(number) + random.choice(symbols)
#print(password)

#genarating password
for i in range(password_length-4):
    random_pick = random.choice(password_pool)
    password += random_pick
    
# converting the string into list so that we can shuffle it    
password_list = list(password)
random.shuffle(password_list)
password = ''.join(password_list)

# showing final password
print(f"Your generated password is {password} ")

#end
