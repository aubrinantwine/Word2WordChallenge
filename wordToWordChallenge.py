# importing libraries:
import random

# creating the list of possible words:
# WORKING
possibleWords = []
inputFile = open("/Users/aubrin/PythonProjects/CS_303E/wordlist", "r")
line = inputFile.readline().strip()
while line:
    if len(line) == 4:
        possibleWords.append(line)
    line = inputFile.readline().strip()

# main program that gives a user a starting word and target word to solve:
# looping until start and target are 2 unique words:
# WORKING
while True:
    start = possibleWords[random.randint(1, len(possibleWords))]
    target = possibleWords[random.randint(1, len(possibleWords))]
    if start == target:
        continue
    else:
        break
# putting start word into a list to make mutation and checking easier:
# WORKING
startIndex = []
for item in start:
    startIndex.append(item)
# user interaction part:
# printing the begining:
# WORKING
print("Welcome! Lets see how many attempts it takes you to turn:")
print(start)
print("into")
print(target)
print()
print("lets begin!")
print()
attempts = 0
# swapping letters
# WORKING
while True:
    checkString = ""
    positionChange = int(input("Which letter position do you want to change? "))
    letterSwap = input("What letter do you want to change it to? ")
    # handels out of index errors and non character errors
    if not positionChange in range(len(start)):
        print("Invalid index, enter 0-3.", end="\n")
        continue
    if not letterSwap.isalpha() or len(letterSwap) != 1:
        print("Must be a single character a-z, try again.", end="\n")
        continue
    # ensures users swap results in a valid word from the word list
    tempHold = []
    for item in startIndex:
        tempHold.append(item)
    tempHold[positionChange] = letterSwap
    tempCheck = ""
    for item in tempHold:
        tempCheck += item
    if tempCheck in possibleWords:
        startIndex[positionChange] = letterSwap
        attempts += 1
    else:
        print("Uh oh! Thats not in our wordlist, try again", end="\n")
        continue
    for item in startIndex:
        checkString += item
    print(checkString)
    print("into", "\n", target, sep="")
    print("attempts: " , attempts)
    print()
# check to determine when user wins
    if checkString == target:
        print("Congrats!")
        print("it took", attempts, "attempts to solve the challenge!")
        break
