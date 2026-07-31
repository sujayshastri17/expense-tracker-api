# Smart Expense Tracker API

## Overview

A REST API built using FastAPI to manage personal expenses. The API allows users to create, retrieve, filter, summarize, and delete expenses. Data is stored in a local JSON file, so no database setup is required.

## Features

* Add a new expense
* View all expenses
* Filter expenses by category
* Calculate total expenses
* Calculate total expenses for a specific category
* Delete an expense
* Automatic OpenAPI/Swagger documentation

## Project Structure

```text
expense-tracker-api/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── pytest.ini
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   ├── utils.py
│   ├── expenses.json
│   └── __init__.py
└── tests/
    ├── conftest.py
    └── test_api.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd expense-tracker-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint                        | Description                 |
| ------ | ------------------------------- | --------------------------- |
| POST   | /expenses                       | Create a new expense        |
| GET    | /expenses                       | Retrieve all expenses       |
| GET    | /expenses?category=Food         | Filter expenses by category |
| GET    | /expenses/summary               | Get total expenses          |
| GET    | /expenses/summary?category=Food | Get total by category       |
| DELETE | /expenses/{expense_id}          | Delete an expense           |

## Technologies Used

* Python 3.13
* FastAPI
* Pydantic
* Pytest
* Uvicorn
