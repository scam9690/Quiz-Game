# Python CLI Quiz Game

A command-line quiz game built in Python that reads questions from a text file (`questions.txt`), quizzes the user for a custom number of turns, calculates final scores and accuracy percentages, and supports replayability.

*Built as part of an internship coding task.*

## Features
- **External Question Bank:** Dynamically loads questions and answers from `questions.txt`.
- **Randomized Gameplay:** Uses Python's `random` module to pick questions so each session feels fresh.
- **Custom Session Length:** Lets the user decide how many questions (turns) they want to answer per round.
- **Instant Feedback & Scoring:** Checks user answers immediately, tracks correct responses, and calculates the final accuracy percentage at the end of the round.
- **Replay Loop:** Allows players to start a new round with a new question count without restarting the program.

## Concepts & Tech Stack
- **Language:** Python 3
- **Standard Library:** `random` (built into Python—no extra `pip` installation required)
- **Core Concepts Used:** File I/O (`open`/`read`), Dictionaries, Loops, String Parsing & Comparison, and Conditional Logic.

## Project Structure
```text
├── task1.py          # Main Python script for the quiz game
├── questions.txt     # Text file containing the quiz questions and answers
└── README.md         # Project documentation
```

## Question File Format
The game expects `questions.txt` to be in the same directory as `task1.py`, with each line formatted as `question|answer`:

```text
What is the capital of India?|New Delhi
Which keyword is used to define a function in Python?|def
```

## Prerequisites
- **Python 3.x** installed on your machine. *(Since this project only uses Python's built-in `random` module, no external dependencies are needed.)*

## How to Run
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate to the project folder:**
   ```bash
   cd your-repo-name
   ```
3. **Run the game:**
   ```bash
   python task1.py
   ```

## How to Play
1. Run `task1.py` in your terminal.
2. Enter the **number of turns** (questions) you want to play.
3. Read each question and type your answer.
4. View your **total correct answers** and **accuracy percentage** at the end of the round.
5. Type `y` when prompted to play another round, or any other key to exit.

## License
This project is licensed under the [MIT License](LICENSE).
