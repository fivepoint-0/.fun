###    This program scrambles words, but keeps the first and last letters intact! You can input sentences as well.
###    fivepoint-0
###    1/24/2019

from random import random
from math import floor

def mixString(input_string):

    #Initiate output array to join strings later.
    output = []

    #Split the sentence input into multiple strings for processing.
    string_set = input_string.split()

    #For each string, randomly mix characters doing the following...:
    for string in string_set:
        
        #If the string length is 1, 2, or 3, our mixing won't change anything.
        if len(string) < 4: return string

        #Keep the first and second characters for joining the output at the end.
        char_1 = string[0]
        char_2 = string[-1]

        #Get the middle of the string, from the first index to the last index.
        #We convert the new string to an array to easily manipulate the characers using loops utilizing indexes.
        rest = list(string[1:-1])

        #Also parse the length, so we can use it for our random number choice.
        middle_length = len(rest)
        
        for index in range(middle_length):

            #random() = [0, 1), so our randomNumber is always a member of the integer set [0, 1, 2, ... , middle_length]
            randomNumber = floor(random() * middle_length)

            #Create a temporary variable at our current index.
            temp = rest[index]

            #Use the random number to our advantage by selecting a random character in our string,
            #and replacing our current index character with the randomly selected one.
            rest[index] = rest[randomNumber]

            #Once finished, make sure we swap the randomNumber index's original character with our original index's
            #original character
            rest[randomNumber] = temp

            #And then loop through the rest of the string up to the last character.
            
        #Join the string afterwards for output.    
        output.append(char_1 + ''.join(rest) + char_2)
    return ' '.join(output)

#Forever loop unless anything other than Yes/Y is input.
while True:
    userInput = input("Input a string> ")
    print(mixString(stringInput) + "\n\n")
