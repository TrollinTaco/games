import tkinter as tk
from tkinter import simpledialog, messagebox
from puzzle.solver import CrosswordSolver
from puzzle.generator import CrosswordGenerator

class CrosswordApp:
    def __init__(self, master, solver):
        self.master = master
        self.solver = solver

        # Autogenerate grid size if not provided
        if solver.grid is None:
            max_word_len = max(len(w) for w in solver.words)
            grid_size = max(max_word_len, len(solver.words)) + 2  # Add some padding
            dimensions = (grid_size, grid_size)
        else:
            dimensions = (len(solver.grid), len(solver.grid[0]))

        self.generator = CrosswordGenerator(solver.words, dimensions)
        self.generator.generate_puzzle()
        self.grid = self.generator.grid
        self.entries = [[None for _ in range(len(self.grid[0]))] for _ in range(len(self.grid))]
        self.create_widgets()

    def create_widgets(self):
        # Create crossword grid
        for r, row in enumerate(self.grid):
            for c, val in enumerate(row):
                entry = tk.Entry(self.master, width=2, font=('Arial', 18), justify='center')
                entry.grid(row=r, column=c, padx=2, pady=2)
                if val == ' ':
                    entry.config(bg='black', state='disabled')
                self.entries[r][c] = entry

        # Create hint buttons
        hint_frame = tk.Frame(self.master)
        hint_frame.grid(row=len(self.grid), column=0, columnspan=len(self.grid[0]))
        for i, word in enumerate(self.solver.words):
            btn = tk.Button(hint_frame, text=self.solver.hints[word], command=lambda w=word: self.ask_answer(w))
            btn.grid(row=i, column=0, sticky='w', pady=2)

    def ask_answer(self, word):
        answer = simpledialog.askstring("Answer", f"Enter answer for: {self.solver.hints[word]}")
        if answer and answer.lower() == word.lower():
            self.fill_word(word)
        else:
            messagebox.showinfo("Incorrect", "That's not correct!")

    def fill_word(self, word):
        for placed in self.generator.placed_words:
            w, row, col, direction = placed
            if w == word:
                dr, dc = (0, 1) if direction == 'across' else (1, 0)
                for i, letter in enumerate(word):
                    r, c = row + dr * i, col + dc * i
                    entry = self.entries[r][c]
                    entry.config(state='normal')
                    entry.delete(0, tk.END)
                    entry.insert(0, letter.upper())
                    entry.config(state='disabled', disabledforeground='black')
                break

def main():
    print("Welcome to the Crossword Puzzle Application!")

if __name__ == "__main__":
    solver = CrosswordSolver.from_config("puzzle/list.config")
    root = tk.Tk()
    root.title("Crossword Puzzle")
    app = CrosswordApp(root, solver)
    root.mainloop()