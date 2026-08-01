# Smart Expense Tracker API

## Overview

Smart Expense Tracker API is a RESTful API built using FastAPI. It allows users to manage daily expenses by adding, viewing, filtering, and calculating total expenses. The application stores expense data in a JSON file and uses Pydantic for request validation.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense
- Prevent duplicate expense IDs
- Store expense data in a JSON file

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- JSON

## Project Structure

```text
expense-tracker/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── expenses.json
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── storage.py
└── tests/
    ├── __init__.py
    └── test_api.py
```

## Installation

1. Clone or download the project.

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the FastAPI application:

```bash
uvicorn src.main:app --reload
```

4. Open your browser and visit:

```
http://127.0.0.1:8000/docs
```

to access the Swagger UI.

## API Endpoints

| Method | Endpoint                | Description                           |
| ------ | ----------------------- | ------------------------------------- |
| GET    | /                       | Returns a welcome message             |
| POST   | /expenses               | Adds a new expense                    |
| GET    | /expenses               | Returns all expenses                  |
| GET    | /expenses?category=Food | Returns expenses filtered by category |
| GET    | /expenses/total         | Returns the total expense amount      |
| DELETE | /expenses/{expense_id}  | Deletes an expense                    |

## Sample Request

```json
{
  "id": 1,
  "title": "Pizza",
  "amount": 250,
  "category": "Food",
  "date": "2026-08-01"
}
```

## Testing

The project includes basic API tests using **pytest** and **FastAPI TestClient**.

Run the tests using:

```bash
pytest
```
