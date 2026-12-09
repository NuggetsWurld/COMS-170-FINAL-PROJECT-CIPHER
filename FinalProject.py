# Alayna Laten
# 0632923
# Program #
# COMS-170-01: Fall 2026
# Due: 
# Program # - Program Description
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------


strAlphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", ".", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
strCipher = ["o", "x", "h", "c", "4", "n", "u", "g", "w", "b", "1", "s", "f", "5", "k", "7", "j", "y", "2", "q", "8", "l", "0", "d", "9", "t", "m", "3", "6", "i", "z", "p", "a", ".", "v", "e", "r"]

print(strAlphabet[0])
print(strCipher[0])

strUserInput = input("Gimme word: ")

strEncrypted = ""

for strCharacter in strUserInput:
    if strCharacter.isupper():
        strAlphabet.index(strCharacter) #find the postion of the character in the index, then find its corrosponding character in the cipher, and replace it.

        strEncrypted += strCharacter
        
    elif strCharacter.islower():
        strAlphabet.index(strCharacter)

        strEncrypted += strCharacter
        
    else:
        strEncrypted += StrCharacter

print("Your encrypted message:",strEncrypted)


## The idea here is that the indexes on the list are the same. so a = o bc both are indexed at 0.
## converting one to the other is the issue now. 
## .isupper and .islower can be usefull here.
## .index is also likely very usefull.



# Add Output of final program as Comments
