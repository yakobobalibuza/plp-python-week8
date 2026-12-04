import random


# Tool 1: Ask for two numbers and perform a basic calculation.
def simple_calculator():
    print("\n--- Simple Calculator ---")

    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numbers. Returning to the main menu.")
        return

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    operation = input("Enter your operation (1-4): ").strip()

    if operation == "1":
        result = first_number + second_number
        print(f"The answer is: {result}")
    elif operation == "2":
        result = first_number - second_number
        print(f"The answer is: {result}")
    elif operation == "3":
        result = first_number * second_number
        print(f"The answer is: {result}")
    elif operation == "4":
        if second_number == 0:
            print("You cannot divide by zero.")
        else:
            result = first_number / second_number
            print(f"The answer is: {result}")
    else:
        print("That operation is not on the menu. Please try again next time.")


# Tool 2: Store tasks in a list and allow the user to manage them.
def todo_list_tool():
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to the main menu")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            task = input("Enter the task you want to add: ").strip()
            if task:
                tasks.append(task)
                print(f"Task added: {task}")
            else:
                print("A task cannot be empty.")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter the task number to remove: "))
                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        print(f"Removed task: {removed_task}")
                    else:
                        print("That task number does not exist.")
                except ValueError:
                    print("Please enter a valid whole number.")

        elif choice == "4":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


# Tool 3: Keep asking the user to guess a random number until they are correct.
def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("\n--- Number Guessing Game ---")
    print("I am thinking of a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < 1 or guess > 10:
            print("Choose a number between 1 and 10.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You guessed the number in {attempts} attempt(s).")
            break


# Main menu: keep running until the user chooses to quit.
def main():
    print("Welcome to the Student Toolkit!")

    while True:
        print("\nChoose a tool:")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Number Guessing Game")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            simple_calculator()
        elif choice == "2":
            todo_list_tool()
        elif choice == "3":
            number_guessing_game()
        elif choice == "4":
            print("Thank you for using the Student Toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not a valid choice. Please enter 1, 2, 3, or 4.")


# Start the program.
if __name__ == "__main__":
    main()
