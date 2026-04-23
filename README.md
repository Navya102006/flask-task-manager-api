# Task Manager REST API

A clean and professional Task Manager REST API built with Python Flask. This project demonstrates core RESTful principles including CRUD operations, status filtering, and basic input validation.

## Features
- **CRUD Operations**: Create, Read, Update, and Delete tasks.
- **In-Memory Storage**: Uses a simple Python list for data storage (no database setup required).
- **Filtering**: Filter tasks by status (e.g., `pending` or `completed`).
- **Validation**: Ensures titles are present and status values are valid.
- **Error Handling**: Custom error responses for 404 and 400 status codes.

## Project Structure
- `app.py`: The single-file Flask application containing all logic and endpoints.

## Prerequisites
- Python 3.x
- Flask (`pip install flask`)

## How to Run
1. **Navigate to the project directory**:
   ```bash
   cd "Task Manager API"
   ```
2. **Install Flask**:
   ```bash
   pip install flask
   ```
3. **Run the application**:
   ```bash
   python app.py
   ```
4. The API will be available at `http://127.0.0.1:5000`.

---

## API Documentation & Sample Requests

### 1. Get All Tasks
- **URL**: `/tasks`
- **Method**: `GET`
- **Optional Query Params**: `status=pending` or `status=completed`
- **Sample Request (Postman)**: `GET http://127.0.0.1:5000/tasks`

### 2. Get Single Task
- **URL**: `/tasks/<id>`
- **Method**: `GET`
- **Sample Request**: `GET http://127.0.0.1:5000/tasks/1`

### 3. Create a New Task
- **URL**: `/tasks`
- **Method**: `POST`
- **Body (JSON)**:
  ```json
  {
      "title": "Buy Groceries",
      "description": "Milk, Eggs, and Bread",
      "status": "pending"
  }
  ```

### 4. Update a Task
- **URL**: `/tasks/<id>`
- **Method**: `PUT`
- **Body (JSON)**:
  ```json
  {
      "title": "Buy Groceries (Updated)",
      "status": "completed"
  }
  ```

### 5. Delete a Task
- **URL**: `/tasks/<id>`
- **Method**: `DELETE`
- **Sample Request**: `DELETE http://127.0.0.1:5000/tasks/1`

---

## Success Response Example
```json
{
    "success": true,
    "message": "Task created successfully.",
    "task": {
        "id": 1,
        "title": "Learn Flask",
        "description": "Build a REST API",
        "status": "pending",
        "created_at": "2023-10-27 10:00:00"
    }
}
```

## Error Response Example
```json
{
    "success": false,
    "errors": [
        "Title is required.",
        "Status must be either 'pending' or 'completed'."
    ]
}
```
