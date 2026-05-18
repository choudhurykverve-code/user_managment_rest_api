# User Management REST API

A REST API built with FastAPI and MySQL for managing users. This project covers user creation, retrieval, updating, and soft deletion.

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy ORM
- Alembic
- MySQL
- Pydantic
- python-dotenv

---

## Project Structure

```
root/
├── main.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
├── alembic/
│   └── versions/
├── config/
│   ├── __init__.py
│   └── database.py
└── app/
    ├── constants/
    │   └── messages.py
    ├── dependencies/
    │   └── db.py
    ├── dto/
    │   ├── user_schema.py
    │   └── response_schema.py
    ├── exceptions/
    │   └── handlers.py
    ├── model/
    │   └── user_model.py
    └── modules/
        └── users/
            ├── user_route.py
            └── user_service.py
```

---

## Setup Instructions

1. Clone the repository

```
git clone <your-repo-url>
cd user_management_rest_api
```

2. Create and activate virtual environment

```
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory

```
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=3306
DB_NAME=user_management_db
```

5. Create the database in MySQL

```sql
CREATE DATABASE user_management_db;
```

6. Run Alembic migrations

```
alembic upgrade head
```

7. Start the server

```
python -m uvicorn main:app --reload
```

---

## API Endpoints

Base URL: `/api/v1`

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /users/ | Create a new user |
| GET | /users/ | Get all users |
| GET | /users/{user_id} | Get user by ID |
| PUT | /users/{user_id} | Update user |
| DELETE | /users/{user_id} | Soft delete user |
| GET | /users/search/?keyword= | Search users by name or email |

---

## Request and Response

### Create User

Request body:
```json
{
    "username": "john",
    "email": "john@example.com",
    "password": "yourpassword"
}
```

Response:
```json
{
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "is_active": true,
    "created_at": "2026-05-18T12:00:00"
}
```

### Update User

Request body (all fields optional):
```json
{
    "username": "john_updated",
    "email": "john_updated@example.com"
}
```

### Delete User

Soft delete only. Sets `is_active` to false. Does not remove the record from the database.

Response:
```json
{
    "message": "User deactivated successfully"
}
```

---

## Error Responses

| Status Code | Meaning |
|-------------|---------|
| 400 | Email already exists |
| 404 | User not found |
| 422 | Validation error |

---

## API Documentation

FastAPI provides auto-generated documentation. After starting the server, open:

```
http://127.0.0.1:8000/docs
```

---

## Notes

- Passwords are stored as plain text in this version. Password hashing will be added in the next phase.
- Authentication and role-based access control will be added in Phase 5.
- Delete is a soft delete operation. Deleted users have `is_active` set to false and do not appear in any listing or search results.

---

## Author

90-Day Python Backend Training - Phase 4 Project