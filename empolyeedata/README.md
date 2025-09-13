# Employee Data API

This Django-based API manages employee records with MongoDB. Below are all available endpoints, their parameters, and request/response formats.

## Base URL

`http://127.0.0.1:8000/`

---

## Endpoints

### 1. Create Employee

- **URL:** `/employees`
- **Method:** POST
- **Body (JSON):**
  ```json
  {
    "employee_id": "E123456",
    "name": "John Doe",
    "department": "Engineering",
    "salary": 50000,
    "joining_date": "2023-01-01",
    "skills": ["Python", "Django"]
  }
  ```
- **Response:**
  - Success: `{ "message": "Employee added successfully", "employee_id": "E123456" }`
  - Error: `{ "error": "Employee ID already exists" }`

---

### 2. Get Employee by ID

- **URL:** `/employees/<employee_id>`
- **Method:** GET
- **Response:**
  - Success: Employee object
  - Error: `Employee not found`

---

### 3. Update Employee

- **URL:** `/employees/<employee_id>/update`
- **Method:** PUT
- **Body (JSON):**
  ```json
  {
    "name": "Jane Doe", // any fields to update
    "department": "HR"
  }
  ```
- **Response:**
  - Success: `{ "message": "Employee updated successfully" }`
  - Error: `Employee not found`

---

### 4. Delete Employee

- **URL:** `/employees/<employee_id>/delete`
- **Method:** DELETE
- **Response:**
  - Success: `{ "message": "Employee deleted successfully" }`
  - Error: `Employee not found`

---

### 5. List Employees by Department

- **URL:** `/employees/by-department?department=<department>`
- **Method:** GET
- **Params:**
  - `department` (required)
- **Response:**
  - Success: List of employees in department, sorted by `joining_date` (desc)
  - Error: `{ "error": "Department required" }`

---

### 6. Average Salary by Department

- **URL:** `/employees/avg-salary`
- **Method:** GET
- **Response:**
  - Success: List of `{ "department": "Engineering", "avg_salary": 50000 }`

---

### 7. Search Employees by Skill

- **URL:** `/employees/search?skill=<skill>`
- **Method:** GET
- **Params:**
  - `skill` (required)
- **Response:**
  - Success: List of employees with the skill
  - Error: `{ "error": "Skill required" }`

---

## Notes

- All responses are in JSON format.
- CSRF protection is disabled for all endpoints.
- MongoDB is used for data storage.

---

## Setup

1. Install dependencies from `requirements.txt` or `Pipfile`.
2. Configure MongoDB connection in `db_connection.py`.
3. Run the server:
   ```sh
   py manage.py runserver
   ```

---
