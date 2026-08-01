import json
import os

FILE_NAME = "expenses.json"

# Create the file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)


def load_expenses():
    """Read all expenses from the JSON file."""
    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    """Save all expenses to the JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)