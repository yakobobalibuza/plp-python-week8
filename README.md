# PLP Python Week 8 - Student Toolkit

## Project description
The Student Toolkit is a menu-driven Python program with three tools: a simple calculator, a to-do list, and a number guessing game. The main menu keeps running until the user chooses to quit.

## Files
- `toolkit_plan.txt` - The plan for the toolkit, its menu, tools, and Python concepts.
- `toolkit.py` - The complete program containing the menu and all three tools.
- `screenshots/` - Screenshots showing the menu, invalid menu input, and each tool working.

## Requirements
- Python 3
- No extra packages are required.

## How to run
1. Open the project folder in Visual Studio Code.
2. Open the terminal in VS Code.
3. Run:

```bash
python toolkit.py
```

If your computer uses the `py` command, run:

```bash
py toolkit.py
```

## How to use
Choose 1 for the calculator, 2 for the to-do list, 3 for the number guessing game, or 4 to quit. Follow the instructions shown on the screen. The program returns to the main menu after each tool finishes.

## Reflection
The hardest part of this project was organizing the tools so that each one works separately while the main menu continues running. The to-do list required careful use of list positions because users choose task numbers starting at 1, while Python list positions start at 0. The longest bug to think through was making sure invalid input, such as letters instead of numbers, did not crash the program. I handled this with `try` and `except` and by checking menu choices before using them. I also made division by zero display a helpful message instead of causing an error. With one more week, I would add a countdown timer and allow users to save their to-do tasks in a file so they are still available after closing the program.
