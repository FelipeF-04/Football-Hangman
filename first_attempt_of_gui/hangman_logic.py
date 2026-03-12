import random

class Hangman:
    def __init__(self):
        self.word = ""
        self.listedword = []
        self.listedblank = []
        self.lives = 8
        self.used_letters = set()
        self.clues = {}
        self.score = 0

    def load_word(self):
        """Load a random word and its associated clues."""
        with open("soccer_players2.txt") as file:
            line = random.choice(file.readlines()).strip()
            name, country, position, club, marketvalue = line.split(",")
            self.word = name.lower()
            self.listedword = list(self.word)
            self.listedblank = ["_" if char.isalpha() else char for char in self.word]
            self.clues = {
                1: country,
                2: position,
                4: club,
                5: marketvalue
            }

    def guess_letter(self, letter):
        """Process a letter guess."""
        if letter in self.used_letters:
            return "already_used"
        self.used_letters.add(letter)

        if letter in self.listedword:
            for i, char in enumerate(self.listedword):
                if char == letter:
                    self.listedblank[i] = letter
            return "correct"
        else:
            self.lives -= 1
            return "wrong"

    def guess_word(self, attempt):
        """Process a word guess."""
        if attempt == self.word:
            self.listedblank = list(self.word)
            return "correct"
        else:
            self.lives -= 2
            return "wrong"