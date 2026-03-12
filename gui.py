import tkinter as tk
from tkinter import messagebox, simpledialog
import random

class HangmanGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Soccer Player Hangman")
        self.root.geometry("800x600")
        
        # Game state variables
        self.difficulty = "hard"
        self.score = 0
        self.lives = 0
        self.guessed_letters = []
        self.word_info = {}
        self.current_word = []
        self.display_word = []
        
        # Setup GUI components
        self.create_widgets()
        self.ask_difficulty()
        
    def create_widgets(self):
        # Hangman canvas
        self.canvas = tk.Canvas(self.root, width=300, height=300, bg="white")
        self.canvas.grid(row=0, column=0, padx=20, pady=20)
        
        # Word display
        self.word_frame = tk.Frame(self.root)
        self.word_frame.grid(row=1, column=0, columnspan=2, pady=20)
        self.word_labels = []
        
        # Clues panel
        self.clues_frame = tk.LabelFrame(self.root, text="Clues")
        self.clues_frame.grid(row=0, column=1, padx=20, pady=20, sticky="n")
        self.clue_labels = {
            'country': tk.Label(self.clues_frame, text="Country: "),
            'position': tk.Label(self.clues_frame, text="Position: "),
            'club': tk.Label(self.clues_frame, text="Club: "),
            'marketvalue': tk.Label(self.clues_frame, text="Market Value: ")
        }
        for i, label in enumerate(self.clue_labels.values()):
            label.grid(row=i, column=0, sticky="w")
        
        # Controls
        self.controls_frame = tk.Frame(self.root)
        self.controls_frame.grid(row=2, column=0, columnspan=2)
        
        self.letter_entry = tk.Entry(self.controls_frame, width=5)
        self.letter_entry.grid(row=0, column=0, padx=5)
        
        tk.Button(self.controls_frame, text="Guess Letter", 
                command=self.guess_letter).grid(row=0, column=1, padx=5)
        tk.Button(self.controls_frame, text="Guess Word", 
                command=self.guess_word).grid(row=0, column=2, padx=5)
        tk.Button(self.controls_frame, text="Used Letters", 
                command=self.show_used_letters).grid(row=0, column=3, padx=5)
        
        # Score and Lives
        self.status_frame = tk.Frame(self.root)
        self.status_frame.grid(row=3, column=0, columnspan=2)
        self.score_label = tk.Label(self.status_frame, text=f"Score: {self.score}")
        self.score_label.pack(side="left", padx=10)
        self.lives_label = tk.Label(self.status_frame, text=f"Lives remaining: {8 - self.lives}")
        self.lives_label.pack(side="left", padx=10)
        
    def ask_difficulty(self):
        self.difficulty = simpledialog.askstring(
            "Difficulty",
            "Select difficulty (easy/medium/hard):",
            parent=self.root
        ).lower()
        self.start_new_game()
        
    def start_new_game(self):
        self.get_word()
        self.setup_word_display()
        self.draw_hangman()
        self.update_clues()
        
    def get_word(self):
        with open("soccer_players.txt") as f:
            lines = f.readlines()
            word = random.choice(lines).strip()
            name, country, position, club, marketvalue = word.split(",")
            self.word_info = {
                'name': name,
                'country': country,
                'position': position,
                'club': club,
                'marketvalue': marketvalue
            }
            self.current_word = list(name.upper())
            self.display_word = ['_ ' if c != ' ' else '  ' for c in self.current_word]
            
            if self.difficulty == "medium":
                self.reveal_letter(0)
            elif self.difficulty == "easy":
                self.reveal_letter(0)
                self.reveal_letter(-1)
    
    def reveal_letter(self, index):
        letter = self.current_word[index]
        for i, c in enumerate(self.current_word):
            if c == letter:
                self.display_word[i] = letter + ' '
        self.current_word[index] = '_'
        
    def setup_word_display(self):
        for label in self.word_labels:
            label.destroy()
        self.word_labels = []
        
        for c in self.display_word:
            label = tk.Label(self.word_frame, text=c, font=("Arial", 24))
            label.pack(side="left", padx=5)
            self.word_labels.append(label)
    
    def draw_hangman(self):
        self.canvas.delete("all")
        # Draw based on lives with corrected order
        if self.lives >= 1:  # Floor
            self.canvas.create_line(50, 250, 250, 250, width=3)
        if self.lives >= 2:  # Full stick (vertical + horizontal)
            self.canvas.create_line(150, 250, 150, 50, width=3)  # Vertical
            self.canvas.create_line(150, 50, 250, 50, width=3)   # Horizontal
            self.canvas.create_line(250, 50, 250, 80, width=3)
        if self.lives >= 3:  # Head
            self.canvas.create_oval(225, 80, 275, 130, width=3)
        if self.lives >= 4:  # Body
            self.canvas.create_line(250, 130, 250, 200, width=3)
        if self.lives >= 5:  # Left arm
            self.canvas.create_line(250, 150, 220, 120, width=3)
        if self.lives >= 6:  # Right arm
            self.canvas.create_line(250, 150, 280, 120, width=3)
        if self.lives >= 7:  # Left leg
            self.canvas.create_line(250, 200, 220, 230, width=3)
        if self.lives >= 8:  # Right leg (game over)
            self.canvas.create_line(250, 200, 280, 230, width=3)
    
    def update_clues(self):
        clue_reveal = {
            1: 'country',
            3: 'position',
            5: 'club',
            7: 'marketvalue'
        }
        for lives, clue in clue_reveal.items():
            if self.lives >= lives:
                self.clue_labels[clue].config(
                    text=f"{clue.capitalize()}: {self.word_info[clue]}"
                )
    
    def guess_letter(self):
        letter = self.letter_entry.get().upper()
        self.letter_entry.delete(0, 'end')
        
        if not letter.isalpha() or len(letter) != 1:
            messagebox.showerror("Error", "Please enter a single letter")
            return
            
        if letter in self.guessed_letters:
            messagebox.showinfo("Info", "You already guessed that letter")
            return
            
        self.guessed_letters.append(letter)
        
        if letter in self.current_word:
            for i, c in enumerate(self.current_word):
                if c == letter:
                    self.display_word[i] = letter + ' '
                    self.current_word[i] = '_'
            self.setup_word_display()
            if '_' not in self.current_word:
                self.score += 1
                self.game_won()
        else:
            self.lives += 1
            self.draw_hangman()
            self.update_clues()
            self.lives_label.config(text=f"Lives remaining: {8 - self.lives}")
            if self.lives >= 8:
                self.game_over()
    
    def guess_word(self):
        guess = simpledialog.askstring("Guess Word", "Enter full name:").upper()
        if guess == self.word_info['name'].upper():
            self.score += 2
            self.game_won()
        else:
            self.lives += 2
            self.draw_hangman()
            self.update_clues()
            self.lives_label.config(text=f"Lives remaining: {8 - self.lives}")
            if self.lives >= 8:
                self.game_over()
    
    def show_used_letters(self):
        messagebox.showinfo("Used Letters", ", ".join(self.guessed_letters))
    
    def game_won(self):
        self.score_label.config(text=f"Score: {self.score}")
        self.reset_for_new_round()
        messagebox.showinfo("Congratulations!", "You guessed correctly!")
        self.start_new_game()
    
    def game_over(self):
        answer = messagebox.askyesno(
            "Game Over",
            f"The player was {self.word_info['name']}\nFinal score: {self.score}\nPlay again?"
        )
        if answer:
            self.reset_game()
        else:
            self.root.destroy()
    
    def reset_for_new_round(self):
        self.lives = 0
        self.guessed_letters = []
        self.lives_label.config(text=f"Lives remaining: {8 - self.lives}")
        for label in self.clue_labels.values():
            label.config(text=label.cget('text').split(':')[0] + ": ")
    
    def reset_game(self):
        self.score = 0
        self.score_label.config(text=f"Score: {self.score}")
        self.reset_for_new_round()
        self.start_new_game()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = HangmanGUI()
    game.run()