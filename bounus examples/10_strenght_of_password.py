password = input("Enter new password:")

result = []
if len(password) >= 8:
    result.append(True)    
else:
    print(False)
    
digit = False
for i in password:
    if i.isdigit():
        digit = True
        
result.append(digit)

alphabet = False
for i in password:
    if i.isalpha():
        alphabet = True
result.append(alphabet)

ALPHABET = False
for i in password:
    if i.isalpha().isupper():
        ALPHABET = True
result.append(ALPHABET)


# print (result)

if all(result): # == True:
    print("Strong Password")
else:
    print("Weak Password")


    
    
print(result)

# all () returns True when all the boolean of list is True

#char.isupper()   # A-Z
#char.islower()   # a-z
#char.isdigit()   # 0-9
#char.isalpha()   # letters only
#char.isalnum()   # letters or digits
#char.isspace()   # spaces/tabs/newlines


#and detect special characters with:

#if not char.isalnum() and not char.isspace():



#       UPDATING CODE FROM USING LIST TO DICTIONARY


result2 = {}


if len(password) >= 8:
    result2["lenght"] = True  
else:
    result2["lenght"] = False
    
digit = False
for i in password:
    if i.isdigit():
        digit = True
        
result2["Digit"] = digit

alphabet = False
for i in password:
    if i.isalpha():
        alphabet = True
result2["alphabet"] = alphabet

ALPHABET = False
for i in password:
    if i.isalpha().isupper():
        ALPHABET = True
result2["ALPHABET"] = ALPHABET


# print (result)

if all(result2): # == True: # here we will have to add .values method to check the Truthness of the values
    # as . values returns a list of values
    
    print("Strong Password")
else:
    print("Weak Password")


    
    
print(result2)