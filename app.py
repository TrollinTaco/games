import random
from flask import Flask, render_template, request, jsonify
from src.puzzle.solver import CrosswordSolver
from src.puzzle.generator import CrosswordGenerator

app = Flask(__name__)

solver = CrosswordSolver.from_config("src/puzzle/list.config")

@app.route("/")
def index():
    # Shuffle words for random layout
    words = solver.words[:]
    random.shuffle(words)

    max_word_len = max(len(w) for w in words)
    grid_size = max(max_word_len, len(words)) + 2
    dimensions = (grid_size, grid_size)
    generator = CrosswordGenerator(words, dimensions)
    generator.generate_puzzle()
    generator.finalize_grid()
    grid = generator.grid
    placed_words = generator.placed_words

    # Assign numbers to word starts
    number_map = {}
    number = 1
    numbered_words = []
    used_starts = set()
    for word, row, col, direction in placed_words:
        key = (row, col)
        if key not in used_starts:
            number_map[key] = number
            numbered_words.append((number, word, direction))
            number += 1
            used_starts.add(key)
        else:
            # If a cell is already numbered (shared start), still add the word to hints
            for n, r, c, d in [(n, r, c, d) for (n, (r, c)) in number_map.items()]:
                if (r, c) == key:
                    numbered_words.append((number_map[key], word, direction))
                    break

    return render_template(
        "index.html",
        grid=grid,
        words=words,
        hints=solver.hints,
        placed_words=placed_words,
        number_map=number_map,
        numbered_words=numbered_words
    )

@app.route("/check_answer", methods=["POST"])
def check_answer():
    data = request.json
    word = data.get("word", "").lower()
    answer = data.get("answer", "").lower()
    correct = word == answer
    return jsonify({"correct": correct})

if __name__ == "__main__":
    app.run(debug=True)