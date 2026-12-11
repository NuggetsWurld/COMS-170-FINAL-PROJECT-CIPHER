# Alayna Laten
# 0632923
# Program #Final Project
# COMS-170-01: Fall 2026
# Due: 12-11-2026
# Program # - Create a substitution cipher that encodes and decodes text!
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# strLowercase          string/list Stores the lowercase alphabet
# strUppercase          string/list Stores the uppercase alphabet
# strCipher             string/list Stores the Cipher that the program uses to encode
# MenuChoice            string      Stores the input of the user in the main() function
# strEncodeInput        string      Stores the user input in the Encode() function
# strEncoded            string      Stores the output of the encoded message
# char                  string      Stores which character in the input is being switched around
# newChar               string      Stores the new character pulled from the cipher/alphabet and put into the output
# strDecodeInput        string      Stores the input to be decoded
# strDecoded            string      Stores the output after being decoded

strLowercase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z", ".", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
strUppercase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", ".", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]

strCipher = ["o", "x", "h", "c", "4", "n", "u", "g", "w", "b", "1", "s", "f", "5", "k", "7", "j", "y", "2", "q", "8", "l", "0", "d", "9", "t", "m", "3", "6", "i", "z", "p", "a", ".", "v", "e", "r"]


def main():
    MenuChoice = "p"

    try:
        while MenuChoice != "X" and MenuChoice != "x":
            PrintMenu()
            MenuChoice = input("Enter an option: ")

            if MenuChoice == "E" or MenuChoice == "e":
                Encode()
            if MenuChoice == "D" or MenuChoice == "d":
                Decode()
    except:
        print("UNKNOWN ERROR")

def PrintMenu():
    try:
        print("------------------------------")
        print("Encode or decode your message!")
        print("------------------------------")
        print("E.) Encode your message")
    
        print("D.) Decode your message")
    
        print("X.) Exit the program")
        print("--------------------")
    except:
        print("UNKOWN ERROR")

def Encode():
    strEncodeInput = input("Enter the message you want to encode: ")
    print("")

    strEncoded = ""
    
    try:
        for char in strEncodeInput:
            if char.isupper():
                newChar = strCipher[strUppercase.index(char)]
                strEncoded += newChar.upper()
        
            elif char.islower():
                newChar = strCipher[strLowercase.index(char)]
                strEncoded += newChar

            elif char.isdigit():
                newChar = strCipher[strLowercase.index(char)]
                strEncoded += newChar

            elif char == ".":
                newChar = strCipher[strLowercase.index(char)]
                strEncoded += newChar
        
            else:
                strEncoded += char
    except:
        print("UKNOWN ERROR")
            

    print("Your encoded message:",strEncoded)
    print("")

def Decode():
    strDecodeInput = input("Enter the message you want to decode: ")
    print("")

    strDecoded = ""

    try:
        for char in strDecodeInput:
            if char.isupper():
                newChar = strUppercase[strCipher.index(char.lower())]
                strDecoded += newChar
    
            elif char.islower():
                newChar = strUppercase[strCipher.index(char)]
                strDecoded += newChar

            elif char.isdigit():
                newChar = strUppercase[strCipher.index(char)]
                strDecoded += newChar

            elif char == ".":
                newChar = strUppercase[strCipher.index(char)]
                strDecoded += newChar

            else:
                strDecoded += char
    except:
        print("UNKNOWN ERROR")

    print("Your decoded message:",strDecoded)
    print("")

main()

# Add Output of final program as Comments
##= RESTART: D:\Mori_discord_bot_VCD_repo\COMS-170-FINAL-PROJECT-CIPHER\FinalProject.py
##------------------------------
##Encode or decode your message!
##------------------------------
##E.) Encode your message
##D.) Decode your message
##X.) Exit the program
##--------------------
##Enter an option: E
##Enter the message you want to encode: I LOVE COMPUTERS
##
##Your encoded message: W SKL4 HKF78Q4Y2
##
##------------------------------
##Encode or decode your message!
##------------------------------
##E.) Encode your message
##D.) Decode your message
##X.) Exit the program
##--------------------
##Enter an option: D
##Enter the message you want to decode: W SKL4 HKF78Q4Y2
##
##Your decoded message: I LOVE COMPUTERS
##
##------------------------------
##Encode or decode your message!
##------------------------------
##E.) Encode your message
##D.) Decode your message
##X.) Exit the program
##--------------------
##Enter an option: X
