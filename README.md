# COMS-170-FINAL-PROJECT-CIPHER
This is a project due for my COMS 170 class- I have to create a cipher in python with the material we learned in class!!

Intro to Programming FINAL PROJECT
Functions – you must begin your program with main() and include at least TWO other functions 
Main function will call either of these functions into play, each function will get input SEPERATELY. The main function just acts as a menu pretty much. 
Then I will make a function to Encrypt a message, this function will accept nothing and return nothing. It will get the users input with a message “Enter your message to be encrypted!” this will then turn your input into a list, where it then detects and converts one character to another. After it LOOPS to encrypt a message it will print the final result after re assembly
The Decryption function will be separately called, will accept no arguments and return nothing, It will work near the same as the encrypt function, taking input, making it a list, and converting it. It will loop the same way, re assemble the sentence and then print out the final statement for the user. 

• Lists – consider the cipher table as a parallel list 
I will use TWO lists. One for the normal alphabet, and one for the encryption. I feel like there has to be a way to replace the characters in one list with the other????? 
• Variables – data input/output to the user will most likely be stored in variables 
• Loops – you will loop through each character to encode/decode; after displaying the user’s encoded/decoded message, loop to the beginning of the program making it ready for the next user 
• Conditions – you will use if/else statements for comparison of characters 
Does this mean that… I would be writing “If ch is A [convert] to 0?
• Menu – your application needs to have a menu of choices (encode message, decode message, exit) with professional formatting that does not exit until the user chooses to exit the program 
• Exception Handling – any possible errors should be handled 
• Professionalism – Your interface throughout the program must be professional in appearance 
Things to think of/take into account:
Putting the words back together???? Do I even have to split anything? (no you don’t- use String traversals)
Can I include a required file in the assignment? Like if I want a file that holds the list is that okay?? (yes I am allowed to- doing this probs isn’t the best option though)
String traversal- A lot of computations involve processing a string one character at a time. Often they start at the beginning, select each character in turn, do something to it, and continue until the end. This pattern of processing is called a traversal.
Since strings are immutable then maybe I can instead make a new string with the old string??
Get the users input, and based on that input it creates a new string of characters with the input. 
Indexing could be useful?
