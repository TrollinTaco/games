import random

class CrosswordGenerator:
    def __init__(self, words, dimensions):
        self.words = sorted(words, key=lambda w: -len(w))  # Place longer words first
        self.dimensions = dimensions
        self.grid = [[' ' for _ in range(dimensions[1])] for _ in range(dimensions[0])]
        self.placed_words = []

    def can_place_word(self, word, row, col, direction):
        dr, dc = (0, 1) if direction == 'across' else (1, 0)
        length = len(word)
        for i, letter in enumerate(word):
            r, c = row + dr * i, col + dc * i
            # Check bounds
            if not (0 <= r < self.dimensions[0] and 0 <= c < self.dimensions[1]):
                return False
            cell = self.grid[r][c]
            if cell != ' ' and cell != letter:
                return False
            # Check for adjacent cells (no touching except at overlaps)
            if cell == ' ':
                # Check above and below for across, left and right for down
                if direction == 'across':
                    # Above
                    if r > 0 and self.grid[r-1][c] != ' ':
                        return False
                    # Below
                    if r < self.dimensions[0]-1 and self.grid[r+1][c] != ' ':
                        return False
                else:
                    # Left
                    if c > 0 and self.grid[r][c-1] != ' ':
                        return False
                    # Right
                    if c < self.dimensions[1]-1 and self.grid[r][c+1] != ' ':
                        return False
        # Check cell before and after the word (no touching at ends)
        before_r, before_c = row - dr, col - dc
        after_r, after_c = row + dr * length, col + dc * length
        if 0 <= before_r < self.dimensions[0] and 0 <= before_c < self.dimensions[1]:
            if self.grid[before_r][before_c] != ' ':
                return False
        if 0 <= after_r < self.dimensions[0] and 0 <= after_c < self.dimensions[1]:
            if self.grid[after_r][after_c] != ' ':
                return False
        return True

    def place_word(self, word, row, col, direction):
        dr, dc = (0, 1) if direction == 'across' else (1, 0)
        for i, letter in enumerate(word):
            r, c = row + dr * i, col + dc * i
            self.grid[r][c] = letter
        self.placed_words.append((word, row, col, direction))

    def generate_puzzle(self):
        for idx, word in enumerate(self.words):
            placed = False
            if idx == 0:
                # Place the first word in the middle, horizontally
                row = self.dimensions[0] // 2
                col = (self.dimensions[1] - len(word)) // 2
                if self.can_place_word(word, row, col, 'across'):
                    self.place_word(word, row, col, 'across')
                    placed = True
            else:
                # Only try to connect this word to existing words (no fallback)
                for placed_word, prow, pcol, pdirection in self.placed_words:
                    for i, pl in enumerate(placed_word):
                        for j, wl in enumerate(word):
                            if pl == wl:
                                # Try to cross at this letter
                                if pdirection == 'across':
                                    # Try placing vertically
                                    row = prow - j
                                    col = pcol + i
                                    if self.can_place_word(word, row, col, 'down'):
                                        self.place_word(word, row, col, 'down')
                                        placed = True
                                        break
                                else:
                                    # Try placing horizontally
                                    row = prow + i
                                    col = pcol - j
                                    if self.can_place_word(word, row, col, 'across'):
                                        self.place_word(word, row, col, 'across')
                                        placed = True
                                        break
                        if placed:
                            break
                    if placed:
                        break
            if not placed:
                print(f"Could not place word (no overlap): {word}")

    def display_grid(self):
        for row in self.grid:
            print(' '.join(row))

    def fill_word(self, word):
        print("Filling word:", word)  # Add this line
        for placed in self.placed_words:
            print("Placed:", placed)  # Add this line
            w, row, col, direction = placed
            if w == word:
                # ...existing code...
                return  # Add this line to exit after filling the word

    def finalize_grid(self):
        """Convert all unused (empty) cells to '#' for black squares."""
        for r in range(self.dimensions[0]):
            for c in range(self.dimensions[1]):
                if self.grid[r][c] == ' ':
                    self.grid[r][c] = '#'

words = ["hello", "world", "python", "crossword", "generator"]
dimensions = (10, 10)
crossword = CrosswordGenerator(words, dimensions)
crossword.generate_puzzle()

for row in crossword.grid:
    print(''.join(row))