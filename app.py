from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# In-memory data storage
tasks = [
    {
        "id": 1,
        "title": "Complete Flask API project",
        "description": "Implement all CRUD endpoints and basic validation.",
        "status": "completed",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    },
    {
        "id": 2,
        "title": "Review REST best practices",
        "description": "Learn more about HATEOAS and status codes.",
        "status": "pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
]
task_id_counter = 3

def find_task(task_id):
    """Helper function to find a task by ID."""
    return next((task for task in tasks if task['id'] == task_id), None)

def validate_task_data(data, require_all=True):
    """Basic validation for task input data."""
    errors = []
    if require_all:
        if 'title' not in data or not data['title'].strip():
            errors.append("Title is required.")
        if 'status' in data and data['status'] not in ['pending', 'completed']:
            errors.append("Status must be either 'pending' or 'completed'.")
    else:
        if 'title' in data and not data['title'].strip():
            errors.append("Title cannot be empty.")
        if 'status' in data and data['status'] not in ['pending', 'completed']:
            errors.append("Status must be either 'pending' or 'completed'.")
    return errors

@app.route('/tasks', methods=['GET'])
def get_tasks():
    """
    Retrieve all tasks.
    Supports filtering by status via query parameter: /tasks?status=pending
    """
    status_filter = request.args.get('status')
    
    if status_filter:
        filtered_tasks = [task for task in tasks if task['status'] == status_filter.lower()]
        return jsonify({
            "success": True,
            "count": len(filtered_tasks),
            "tasks": filtered_tasks
        }), 200
    
    return jsonify({
        "success": True,
        "count": len(tasks),
        "tasks": tasks
    }), 200

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Retrieve a single task by ID."""
    task = find_task(task_id)
    if not task:
        return jsonify({
            "success": False,
            "message": f"Task with ID {task_id} not found."
        }), 404
    
    return jsonify({
        "success": True,
        "task": task
    }), 200

@app.route('/tasks', methods=['POST'])
def create_task():
    """Create a new task."""
    global task_id_counter
    data = request.get_json()
    
    if not data:
        return jsonify({
            "success": False,
            "message": "No data provided."
        }), 400
    
    # Validate input
    errors = validate_task_data(data)
    if errors:
        return jsonify({
            "success": False,
            "errors": errors
        }), 400
    
    new_task = {
        "id": task_id_counter,
        "title": data['title'],
        "description": data.get('description', ""),
        "status": data.get('status', "pending"),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    tasks.append(new_task)
    task_id_counter += 1
    
    return jsonify({
        "success": True,
        "message": "Task created successfully.",
        "task": new_task
    }), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task."""
    task = find_task(task_id)
    if not task:
        return jsonify({
            "success": False,
            "message": f"Task with ID {task_id} not found."
        }), 404
    
    data = request.get_json()
    if not data:
        return jsonify({
            "success": False,
            "message": "No data provided."
        }), 400
    
    # Validate input (partial update allowed)
    errors = validate_task_data(data, require_all=False)
    if errors:
        return jsonify({
            "success": False,
            "errors": errors
        }), 400
    
    # Update fields if provided
    if 'title' in data:
        task['title'] = data['title']
    if 'description' in data:
        task['description'] = data['description']
    if 'status' in data:
        task['status'] = data['status']
        
    return jsonify({
        "success": True,
        "message": "Task updated successfully.",
        "task": task
    }), 200

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task by ID."""
    global tasks
    task = find_task(task_id)
    if not task:
        return jsonify({
            "success": False,
            "message": f"Task with ID {task_id} not found."
        }), 404
    
    tasks = [t for t in tasks if t['id'] != task_id]
    
    return jsonify({
        "success": True,
        "message": f"Task with ID {task_id} has been deleted."
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "message": "Resource not found."
    }), 404

@app.errorhandler(400)
def bad_request(error):
    return jsonify({
        "success": False,
        "message": "Bad request. Please check your JSON format."
    }), 400

if __name__ == '__main__':
    app.run(debug=True)
