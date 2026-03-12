import tkinter as tk
from tkinter import messagebox, simpledialog
import random

class HangmanGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Soccer Player Hangman ⚽")
        self.root.state('zoomed')
        
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f0f0")
        
        # Game constants
        self.MAX_LIVES = 7
        self.COLORS = {
            "background": "#f0f0f0",
            "canvas_bg": "#ffffff",
            "text": "#333333",
            "correct": "#4CAF50",
            "wrong": "#F44336",
            "accent": "#2196F3"
        }
    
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
        self.create_difficulty_menu()
        self.start_new_game()
        
    def create_widgets(self):
        # Main container
        self.main_frame = tk.Frame(self.root, bg=self.COLORS["background"])
        self.main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Hangman canvas
        self.canvas = tk.Canvas(self.main_frame, width=400, height=400, 
                              bg=self.COLORS["canvas_bg"], highlightthickness=2,
                              highlightbackground=self.COLORS["accent"])
        self.canvas.grid(row=0, column=0, padx=20, pady=20, rowspan=4)
        
        # Clues panel
        self.clues_frame = tk.LabelFrame(
            self.main_frame,
            text=" Clues 🕵️ ",
            font=("Arial", 12, "bold"),
            bg=self.COLORS["background"],
            fg=self.COLORS["text"]
        )  
        self.clues_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        self.clue_labels = {
            'country': self.create_clue_label("Country: ", "🌍"),
            'position': self.create_clue_label("Position: ", "⚽"),
            'club': self.create_clue_label("Most iconic Club: ", "🏟️"),
            'marketvalue': self.create_clue_label("Highest market Value: ", "💶")
        }
        
        # Word display
        self.word_frame = tk.Frame(self.main_frame, bg=self.COLORS["background"])
        self.word_frame.grid(row=1, column=1, pady=40, sticky="ew")
        self.word_labels = []
        
        # Controls
        self.controls_frame = tk.Frame(self.main_frame, bg=self.COLORS["background"])
        self.controls_frame.grid(row=2, column=1, pady=20, sticky="ew")
        
        self.letter_entry = tk.Entry(self.controls_frame, width=8, font=("Arial", 16),
                                   justify="center", highlightthickness=1)
        self.letter_entry.grid(row=0, column=0, padx=5)
        self.letter_entry.bind("<Return>", lambda e: self.guess_letter())
        
        button_style = {
            "bg": self.COLORS["accent"],
            "fg": "white",
            "activebackground": "#1976D2",
            "font": ("Arial", 10, "bold"),
            "padx": 12,
            "pady": 6
        }
        
        tk.Button(self.controls_frame, text="Guess Letter", **button_style,
                command=self.guess_letter).grid(row=0, column=1, padx=5)
        tk.Button(self.controls_frame, text="Guess Word", **button_style,
                command=self.guess_word).grid(row=0, column=2, padx=5)
        
        # Used letters display
        self.used_letters_frame = tk.LabelFrame(self.main_frame, 
                                              text=" Used Letters 📝 ",
                                              bg=self.COLORS["background"])
        self.used_letters_frame.grid(row=3, column=1, sticky="ew")
        self.used_letters_label = tk.Label(self.used_letters_frame, 
                                         font=("Arial", 14),
                                         bg=self.COLORS["background"])
        self.used_letters_label.pack()
        
        # Status bar
        self.status_frame = tk.Frame(self.main_frame, bg=self.COLORS["accent"])
        self.status_frame.grid(row=4, column=0, columnspan=2, sticky="ew")
        
        self.score_label = tk.Label(self.status_frame, 
                                  text=f"Score: {self.score} 🏆",
                                  font=("Arial", 12, "bold"),
                                  bg=self.COLORS["accent"], fg="white")
        self.score_label.pack(side="left", padx=20)
        
        self.lives_label = tk.Label(self.status_frame, 
                                  text=f"Lives: {self.MAX_LIVES - self.lives} ❤️",
                                  font=("Arial", 12, "bold"),
                                  bg=self.COLORS["accent"], fg="white")
        self.lives_label.pack(side="right", padx=20)
        
        # Configure grid weights
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(1, weight=1)
        
    def create_clue_label(self, text, icon):
        frame = tk.Frame(self.clues_frame, bg=self.COLORS["background"])
        frame.pack(fill=tk.X, pady=5)
        tk.Label(frame, text=icon, font=("Arial", 14), 
               bg=self.COLORS["background"]).pack(side="left", padx=5)
        label = tk.Label(frame, text=text, font=("Arial", 12), 
                        bg=self.COLORS["background"], anchor="w",width=20)
        label.pack(side="left", fill=tk.X, expand=True)
        return label
        
    def create_difficulty_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)
        
        game_menu = tk.Menu(menu_bar, tearoff=0)
        game_menu.add_command(label="New Game", command=self.reset_game)
        game_menu.add_separator()
        '''game_menu.add_radiobutton(label="Easy", variable=tk.StringVar(value=self.difficulty), 
                                 command=lambda: self.set_difficulty("easy"))
        game_menu.add_radiobutton(label="Medium", variable=tk.StringVar(value=self.difficulty), 
                                 command=lambda: self.set_difficulty("medium"))
        game_menu.add_radiobutton(label="Hard", variable=tk.StringVar(value=self.difficulty), 
                                 command=lambda: self.set_difficulty("hard"))'''
        menu_bar.add_cascade(label="Game", menu=game_menu)
        
    def set_difficulty(self, difficulty):
        self.difficulty = difficulty
        self.start_new_game()
        
    def start_new_game(self):
        self.reset_for_new_round()
        self.get_word()
        self.setup_word_display()
        self.draw_hangman()
        self.update_clues()
        self.update_used_letters()
        
    def get_word(self):
        try:
            with open("hangman/soccer_players.txt", "r") as f:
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
        except FileNotFoundError:
            messagebox.showerror("Error", "hangman/soccer_players.txt file not found!")
            self.root.destroy()
            return

        # Process word display
        self.current_word = []
        self.display_word = []
        for c in name.upper():
            if c == ' ':
                self.display_word.append('  ')
                self.current_word.append(' ')
            else:
                self.display_word.append('_ ')
                self.current_word.append(c)

        # Difficulty-based reveals
        '''if self.difficulty == "medium":
            self.reveal_letter(0)
        elif self.difficulty == "easy":
            self.reveal_letter(0)
            self.reveal_letter(-1)'''
    
    def reveal_letter(self, index):
        """Reveal letters without modifying current_word structure"""
        try:
            letter = self.current_word[index]
            # Reveal ALL instances of the letter
            for i, c in enumerate(self.current_word):
                if c == letter and self.display_word[i] == '_ ':
                    self.display_word[i] = letter + ' '
            self.setup_word_display()
        except IndexError:
            pass
        
    def setup_word_display(self):
        for label in self.word_labels:
            label.destroy()
        self.word_labels = []
        
        for c in self.display_word:
            label = tk.Label(self.word_frame, text=c, font=("Courier", 28, "bold"),
                           bg=self.COLORS["background"], fg=self.COLORS["text"])
            label.pack(side="left", padx=3)
            self.word_labels.append(label)
    

    # Updated drawing sequence
    def draw_hangman(self):
        self.canvas.delete("all")
        base_color = "#795548"
        body_color = self.COLORS["wrong"]
        
        # Life 1: Gallows structure
        if self.lives >= 1:
            self.canvas.create_line(50, 350, 250, 350, width=5, fill=base_color)  # Base
            self.canvas.create_line(150, 350, 150, 50, width=5, fill=base_color)  # Vertical
            self.canvas.create_line(150, 50, 250, 50, width=5, fill=base_color)  # Horizontal
        
        # Life 2: Head
        if self.lives >= 2:
            self.canvas.create_oval(225, 75, 275, 125, width=3, outline=body_color)
        
        # Life 3: Body
        if self.lives >= 3:
            self.canvas.create_line(250, 125, 250, 250, width=3, fill=body_color)
        
        # Life 4: Left arm
        if self.lives >= 4:
            self.canvas.create_line(250, 150, 220, 180, width=3, fill=body_color)
        
        # Life 5: Right arm
        if self.lives >= 5:
            self.canvas.create_line(250, 150, 280, 180, width=3, fill=body_color)
        
        # Life 6: Left leg
        if self.lives >= 6:
            self.canvas.create_line(250, 250, 230, 300, width=3, fill=body_color)
        
        # Life 7: Right leg (game over)
        if self.lives >= 7:
            self.canvas.create_line(250, 250, 270, 300, width=3, fill=body_color)

    def update_clues(self):
        clue_reveal = {1: 'country', 3: 'position', 5: 'club', 6: 'marketvalue'}
        for lives, clue in clue_reveal.items():
            if self.lives >= lives:
                text = f"{self.word_info[clue]}"
                if clue == 'marketvalue':
                    text = f"€{text} million"
                self.clue_labels[clue].config(
                    text=f"{self.clue_labels[clue].cget('text').split(':')[0]}: {text}",
                    fg=self.COLORS["text"]
                )
                
    def update_used_letters(self):
        self.used_letters_label.config(text=", ".join(self.guessed_letters),
                                     fg=self.COLORS["text"])
        
    def show_error(self, title, message):
        self.letter_entry.config(highlightcolor=self.COLORS["wrong"])
        messagebox.showerror(title, message)
        self.root.after(1000, lambda: self.letter_entry.config(highlightcolor=self.COLORS["accent"]))
        
    def guess_letter(self):
        letter = self.letter_entry.get().upper()
        self.letter_entry.delete(0, 'end')
        
            
        # Input validation
        #if not letter.isalpha() or len(letter) != 1:
        if len(letter) != 1 or (not letter.isalpha() and letter != "'"):
            self.show_error("Invalid Input", "Please enter a single letter")
            return
        
        # Check duplicate guess
        if letter in self.guessed_letters:
            messagebox.showinfo("Info", "You already guessed that letter")
            return
        
        self.guessed_letters.append(letter)
        self.update_used_letters()
        
        # CORRECTED LOGIC: Only deduct lives for wrong guesses
        if letter in self.current_word:
            # Handle correct guess
            for i, c in enumerate(self.current_word):
                if c == letter:
                    self.display_word[i] = letter + ' '
                    self.current_word[i] = '_'
            self.setup_word_display()
            if all(c in ('_', ' ') for c in self.current_word):
                if self.lives <= 2:
                    self.score += 2
                    self.game_won()
                else:
                    self.score += 1
                    self.game_won()
        else:  # Only deduct life for wrong guesses
            self.lives += 1
            self.draw_hangman()
            self.update_clues()
            self.lives_label.config(text=f"Lives: {self.MAX_LIVES - self.lives} ❤️")
            if self.lives >= self.MAX_LIVES:
                self.game_over()
            
    
    def guess_word(self):
        guess = simpledialog.askstring("Guess Word", "Enter full name:").lower()
        if guess is None:
            return 
        if guess == self.word_info['name']:
            if self.lives <= 2:
                self.score += 3
                self.game_won()
            elif self.lives <= 4:
                self.score += 2
                self.game_won()
            else:
                self.score += 1
                self.game_won()
        else:
            self.lives += 2
            self.draw_hangman()
            self.update_clues()
            self.lives_label.config(text=f"Lives: {self.MAX_LIVES - self.lives} ❤️")

            messagebox.showinfo("Incorrect", "Wrong player name!")
            if self.lives >= self.MAX_LIVES:
                self.game_over()
    
    def game_won(self):
        self.score_label.config(text=f"Score: {self.score} 🏆")
        self.reset_for_new_round()
        messagebox.showinfo("Congratulations!", "You guessed correctly!")
        self.start_new_game()
    
    def game_over(self):
        answer = messagebox.askyesno(
            "Game Over",
            f"The player was {self.word_info['name']}\n"
            f"Final score: {self.score}\n\n"
            "Play again?"
        )
        # Reset game properly
        if answer:
            self.reset_game()
        else:
            self.root.destroy()
    
    def reset_for_new_round(self):
        self.lives = 0
        self.guessed_letters = []
        self.lives_label.config(text=f"Lives: {self.MAX_LIVES} ❤️")
        for label in self.clue_labels.values():
            label.config(text=label.cget('text').split(':')[0] + ": ",
                        fg=self.COLORS["text"])
        self.update_used_letters()
    
    def reset_game(self):
        self.score = 0
        self.score_label.config(text=f"Score: {self.score} 🏆")
        self.reset_for_new_round()
        self.start_new_game()
    
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = HangmanGUI()
    game.run()


#Xabi alonso
#long names