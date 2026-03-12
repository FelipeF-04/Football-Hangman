# hangman_gui.py
import tkinter as tk
from tkinter import messagebox
from hangman.first_attempt_of_gui.hangman_logic import Hangman

class HangmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.game = Hangman()
        self.game.load_word()

        # Word display
        self.word_label = tk.Label(root, text=" ".join(self.game.listedblank), font=("Arial", 18))
        self.word_label.pack()

        # Lives display
        self.lives_label = tk.Label(root, text=f"Lives: {self.game.lives}", font=("Arial", 14))
        self.lives_label.pack()

        # Used letters display
        self.used_label = tk.Label(root, text="Used Letters: None", font=("Arial", 14))
        self.used_label.pack()

        # Input and buttons
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack()

        self.guess_button = tk.Button(root, text="Guess Letter", command=self.guess_letter)
        self.guess_button.pack()

        self.guess_word_button = tk.Button(root, text="Guess Word", command=self.guess_word)
        self.guess_word_button.pack()

        # Clue display
        self.clue_label = tk.Label(root, text="", font=("Arial", 14))
        self.clue_label.pack()

    def guess_letter(self):
        letter = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)

        if not letter.isalpha() or len(letter) != 1:
            messagebox.showerror("Error", "Enter a single valid letter.")
            return

        result = self.game.guess_letter(letter)
        if result == "already_used":
            self.clue_label.config(text="You already used this letter!")
        elif result == "correct":
            self.clue_label.config(text="Correct guess!")
        else:
            self.clue_label.config(text="Wrong guess!")

        # Update UI
        self.update_ui()

    def guess_word(self):
        word = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)

        result = self.game.guess_word(word)
        if result == "correct":
            self.clue_label.config(text="You guessed the word!")
        else:
            self.clue_label.config(text="Wrong guess!")

        # Update UI
        self.update_ui()

    def update_ui(self):
        """Update the UI based on the game's current state."""
        self.word_label.config(text=" ".join(self.game.listedblank))
        self.lives_label.config(text=f"Lives: {self.game.lives}")
        self.used_label.config(text=f"Used Letters: {', '.join(self.game.used_letters)}")

        if self.game.lives <= 0:
            messagebox.showerror("Game Over", f"You lost! The word was {self.game.word}")
            self.root.quit()
        elif "_" not in self.game.listedblank:
            messagebox.showinfo("Victory", "Congratulations! You guessed the word!")
            self.root.quit()

# Start the Tkinter app
if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()