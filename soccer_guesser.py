#1/12/25
import sys
import random

#See game_hard for brief explanation.
#word1= backup to compare at the end
#listedword= the current string that is being modified each round


#02/02/25
#when the player guess the player in the very first round, +5 (live == 0)
#when the player guess the player in the second round, +3 (live ==1 )

def main():
    letters = []
    global difficulty
    difficulty = input("Select the difficulty: (easy / medium / hard) ").lower().strip()
    if difficulty[0] == "h":#no clues
        game_hard(letters)
    elif difficulty[0] == "m":#1clue
        game_medium(letters)
    elif difficulty[0] == "e":#2clues
        game_easy(letters)

def get_word():
    with open("soccer_players.txt") as File:
        choose = File.readlines()
        word = random.choice(choose)
        word = word.rstrip()
        return word

def game_hard(letters,lives=0, score=1):#score must be 1 at the beggining because before the recursion occurs (next round), the current score must be shown, which will be 1 if the player guesses
    #score = score
    word = get_word()
    global country
    global position
    global club
    global marketvalue
    name, country, position, club, marketvalue = word.split(",")

    word1 = list(name)#as i am changing the values of listedword down in the "guess function" i need to have a backup to then compare it with the guess
    listedword = list(name) # to make the selected word independent by letter, so i will be comapring it by character and not by the entire string
    blank = len(name) * "_ "
    listedblank = list(blank) #to print the word in the following format: _ _ _ _ _ _. I am making it a list() bc I want to make each element independent to compare them individually later.
    print("\n"*7) #I changed this previous "6" because of the clear function was not working properly with the console

    for i1 in range(len(listedword)):
        if listedword[i1] == " ":
            whitespace_position = i1
            listedblank.pop(whitespace_position*2)
            listedblank.insert(whitespace_position*2, " ")
#    WRONG WAY:
#    for i1 in listedword:
#        if i1 == " ":
#            whitespace_position = listedword.index(" ")
#            listedblank.pop(whitespace_position*2)
#            listedblank.insert(whitespace_position*2, " ")
    #print("\n",blank)
    for i in listedblank:
        print(i,end="")
    #print("\n")
    #print(name)

    game_interface(score,word1,listedword,letters,listedblank)

def game_interface(score,word1,listedword,letters,listedblank,lives=0):
    score = score
    str = ""
    letters = []
    while lives <= 8:
        letter = input("\nletter: ")
        if len(letter) >= 2:
            print("\nGuess 1 letter per turn. Please try again                      ") #console aesthetic. If not, the longest sentence: "it seems that you missclicked a whitespace. Please try again" will override the shorter ones when the function clear() runs 
            clear(4)
            continue
        if letter == "*": #TO GUESS THE WORD
            attempt = input("\nthe word is: ")
            if word_guessed(attempt,word1) == True:
                if lives <= 1:
                    print("\nYOU GOT IT!!!!\n\nNext round. You score is",score)     #here
                    letters.clear()
                    lives = 0
                    if difficulty == "hard":
                        game_hard(letters, lives,score+3)
                    elif difficulty == "medium":
                        game_medium(letters, lives,score+3)
                    elif difficulty == "easy":
                        game_easy(letters, lives,score+3)
                print("\nYOU GOT IT!!!!\n\nNext round. You score is",score)
                letters.clear()
                game_hard(letters, lives,score+2) ##############
            else:
                lives += 2 #lives +2, bc this will happen when the player is trying to guess straight the word, if the word is wrong, then the penalty will be worse than trying to guess by character
                wrong(lives,word1,score)
                for i in listedblank:#to print the blank spaces
                    print(i,end="")
                continue
        elif letter == "?": # TO KNOW WHICH CHARACTERS I HAVE USED SO FAR IN THE CURRENT ROUND
            print("\nYou have already used:",*letters)
            clear(4)
            continue
        elif letter == " " or letter == "": # TO AVOID A MISSCLICK
            print("\nit seems that you missclicked a whitespace. Please try again")
            clear(4)
            continue
        if letter in letters:
            print("\nYou already tried this letter. Please try again               ")
            clear(4)
            continue
        else:
            a = guess(listedword,listedblank,letter)
            letters.append(letter)
            if a == False:
                lives += 1
                print("\n"," "*60)
                clear(11)
                wrong(lives,word1,score)
                for i in listedblank:#to print the blank spaces
                    print(i,end="")

                if lives >= 1:
                    print("  ==>", "CLUES:",country, end="")
                    if lives >= 2:
                        print("  -> ",position, end="")
                        if lives >= 4:
                            print("  -> ",club, end="")
                            if lives >= 5:
                                print("  -> ", marketvalue, end="")

                continue

            else:
                print("\n"," "*60)
                clear(4)
                print(str.join(a),end="")
                if "_" not in a: # when all the "_" have been replaced with actual letters
                    while listedblank.count(" "):#to remove all the blank spaces to then compare them with the backup word
                        listedblank.remove(" ")
                    for i in word1: # as this code will only run when in the listedblank there are no more blanks, then now i'm able to delete all the whitespaces to compare both strings or names
                        if " " in word1:
                            word1.remove(" ")
                            listedword.remove(" ")
###### HEREEEE          
                    if listedblank == word1:
                        if lives <= 1:
                            print("\nYOU GOT IT!!!!\n\nNext round. You score is",score+2)
                            letters.clear()
                            lives = 0
                            if difficulty == "hard":
                                game_hard(letters, lives,score+2)
                            elif difficulty == "medium":
                                game_medium(letters, lives,score+2)
                            elif difficulty == "easy":
                                game_easy(letters, lives,score+2)
                        print("\nYOU GOT IT!!!!\n\nNext round. You score is",score)
                        letters.clear()
                        lives = 0
                        if difficulty == "hard":
                            game_hard(letters, lives,score+1)
                        elif difficulty == "medium":
                            game_medium(letters, lives,score+1)
                        elif difficulty == "easy":
                            game_easy(letters, lives,score+1)

                else:
                    continue

def guess(listedword,listedblank,letter):
    if letter not in listedword:
        return False
    for i in listedword:
        if i == letter:
            a = listedword.count(i)
            if a > 1:
                while a > 0:
                    guess1 = listedword.index(i)
                    listedblank.pop(guess1*2)#bc in the blank spaces i added a whitespace + the underscore, but that way at the moment of creating the list each character is counted by itselt (1 undercore + 1 whitespace) that's why at the moment of replacing i need to multiply by 2
                    listedblank.insert(guess1*2,letter)
                    listedword.pop(guess1)
                    listedword.insert(guess1,".")
                    a -= 1
            elif a == 1:
                guess1 = listedword.index(i) #the position where the guess is located
                listedblank.pop(guess1*2)#bc in the blank spaces i added a whitespace + the underscore, but that way at the moment of creating the list each character is counted by itselt (1 undercore + 1 whitespace) that's why at the moment of replacing i need to multiply by 2
                listedblank.insert(guess1*2,letter) #(POSITION TO INSERT, LETTER GUESSED)
            else:
                continue
    return listedblank


def word_guessed(attempt, word1):
    attempt = list(attempt)
    if attempt == word1:
        return True
    else:
        return False


def wrong(lives,word1,score):
    hang =["\n        |\n        |\n        |\n        |\n        |\n", "    ____\n   |    |\n        |\n        |\n        |\n        |\n", "    ____\n   |    |\n   O    |\n        |\n        |\n        |\n", "    ____\n   |    |\n   O    |\n   |    |\n        |\n        |\n", "    ____\n   |    |\n   O    |\n   |\\   |\n        |\n        |\n","    ____\n   |    |\n   O    |\n  /|\\   |\n        |\n        |\n","    ____\n   |    |\n   O    |\n  /|\\   |\n    \\   |\n        |\n","    ____\n   |    |\n   O    |\n  /|\\   |\n  / \\   |\n        |\n"]
    if lives == 7:
        print(hang[lives])
        print("\nThe player was: ", end="")
        for i in word1:
            print(i, end="")
        print("\nYou got", score,"pts")
        sys.exit("\nYOU LOST!")
    else:
        print(hang[lives])
        print("\n"," "*60)
        clear(2)



def game_medium(letters,lives=0, score=1):
    word = get_word()
    global country
    global position
    global club
    global marketvalue
    name, country, position, club, marketvalue = word.split(",")
    word1 = list(name)
    listedword = list(name) 
    blank = len(name) * "_ "
    listedblank = list(blank) 
    for i1 in range(len(listedword)):
        if listedword[i1] == " ":
            whitespace_position = i1
            listedblank.pop(whitespace_position*2)
            listedblank.insert(whitespace_position*2, " ")
    listedblank.pop(0)
    listedblank.insert(0,listedword[0])
    listedword.pop(0)
    listedword.insert(0,".")
    print("\n"*7)
    for i in listedblank:
        print(i,end="")
    game_interface(score,word1,listedword,letters,listedblank)

def game_easy(letters,lives=0, score=1):
    word = get_word()
    global country
    global position
    global club
    global marketvalue
    name, country, position, club, marketvalue = word.split(",")
    word1 = list(name)
    listedword = list(name) 
    blank = len(name) * "_ "
    listedblank = list(blank) 
    for i1 in range(len(listedword)):
        if listedword[i1] == " ":
            whitespace_position = i1
            listedblank.pop(whitespace_position*2)
            listedblank.insert(whitespace_position*2, " ")
    listedblank.pop(0)
    listedblank.insert(0,listedword[0])
    listedword.pop(0)
    listedword.insert(0,".")
    listedblank.pop();listedblank.pop()
    listedblank.append(listedword[-1])
    print("\n"*7)
    for i in listedblank:
        print(i,end="")
    game_interface(score,word1,listedword,letters,listedblank)


def clear(lines=1):
    LINE_UP = '\033[1A'
    LINE_CLEAR = '\x1b[2k'
    for _  in range(lines):
        print(LINE_UP, end=LINE_CLEAR)


main()