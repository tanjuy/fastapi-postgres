# FastAPI PostgreSQL Quiz API

A simple REST API project developed to practice FastAPI and PostgreSQL integration

The application allow users to create questions with multiple choices, retrieve individual questions, and view their answer choices.

## Features

+ Create questions with multiple answer choices.
+ Retrieve a question by its ID
+ Retrieve all choices associated with a question.

## Technologies

+ Python
+ FastAPI
+ PostgreSQL
+ SQLAlchemy
+ Pydantic
+ Uvicorn 


## API Endpoints

| Method | Endpoint                  | Description                        |
| ------ | ------------------------- | ---------------------------------- |
| `POST` | `/questions/`             | Create a question with its choices |
| `GET`  | `/question/{question_id}` | Retrieve a question by ID          |
| `GET`  | `/choices/{question_id}`  | Retrieve choices for a question    |

## Example Request

### Create a question

POST `/questions`

Request body

```json
{
  "question_text": "What is Python?",
  "choices": [
    {
      "choice_text": "A programming language",
      "is_correct": true
    },
    {
      "choice_text": "A database",
      "is_correct": false
    },
    {
      "choice_text": "An operating system",
      "is_correct": false
    }
  ]
}
``` 

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-postgres.git
cd fastapi-postgres
```

Install project dependencies

```bash
uv sync
```

## Database Configuration

Create a PostgreSQL database and configure the database connection in the project.

Make sure PostgreSQL is running before starting the application.

## Running the Application

Start the development server

```bash
uv run fastapi dev
```

Open the interactive API documentation:

+ Swagger UI: http://127.0.0.1:8000/docs
+ ReDoc: http://127.0.0.1:8000/redoc

## Learning Resources

This project was developed for educational purposes while learning FastAPI

+ [FastAPI Documentation](https://fastapi.tiangolo.com/learn/) 
+ [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
+ [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## License

This project is intended for educational purposes.

