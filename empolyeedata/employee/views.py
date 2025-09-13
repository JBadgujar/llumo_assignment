from django.http import JsonResponse, HttpResponseNotFound
from django.views.decorators.csrf import csrf_exempt
import json
from .models import empolyee_collection
import random
import string

def generate_employee_id():
    return "E" + "".join(random.choices(string.digits, k=6))


@csrf_exempt
def create_employee(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))

        # If no employee_id provided, generate automatically
        employee_id = data.get("employee_id") or generate_employee_id()

        # Ensure employee_id is unique
        if empolyee_collection.find_one({"employee_id": employee_id}):
            return JsonResponse({"error": "Employee ID already exists"}, status=400)

        record = {
            "employee_id": employee_id,
            "name": data.get("name"),
            "department": data.get("department"),
            "salary": int(data.get("salary", 0)),
            "joining_date": data.get("joining_date"),
            "skills": data.get("skills", [])
        }

        empolyee_collection.insert_one(record)
        return JsonResponse({"message": "Employee added successfully", "employee_id": employee_id})
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)


# 2. Get Employee by ID
def get_employee(request, employee_id):
    emp = empolyee_collection.find_one({"employee_id": employee_id}, {"_id": 0})
    if not emp:
        return HttpResponseNotFound("Employee not found")
    return JsonResponse(emp, safe=False)


# 3. Update Employee (Partial update allowed)
@csrf_exempt
def update_employee(request, employee_id):
    if request.method == "PUT":
        data = json.loads(request.body)
        result = empolyee_collection.update_one(
            {"employee_id": employee_id},
            {"$set": data}
        )
        if result.matched_count == 0:
            return HttpResponseNotFound("Employee not found")
        return JsonResponse({"message": "Employee updated successfully"})

# 4. Delete Employee
@csrf_exempt
def delete_employee(request, employee_id):
    if request.method == "DELETE":
        result = empolyee_collection.delete_one({"employee_id": employee_id})
        if result.deleted_count == 0:
            return HttpResponseNotFound("Employee not found")
        return JsonResponse({"message": "Employee deleted successfully"})




# 5. List Employees by Department
@csrf_exempt
def list_employees_by_department(request):
    print("list_employees_by_department view called")
    department = request.GET.get("department")
    # print(department)
    if not department:
        return JsonResponse({"error": "Department required"}, status=400)

    employees = list(empolyee_collection.find(
        {"department": department},
        {"_id": 0}
    ).sort("joining_date", -1))

    return JsonResponse(employees, safe=False)


# 6. Average Salary by Department
def avg_salary_by_department(request):
    pipeline = [
        {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
        {"$project": {"_id": 0, "department": "$_id", "avg_salary": 1}}
    ]
    result = list(empolyee_collection.aggregate(pipeline))
    print(result)
    return JsonResponse(result, safe=False)


# 7. Search Employees by Skill
def search_employees_by_skill(request):
    skill = request.GET.get("skill")
    if not skill:
        return JsonResponse({"error": "Skill required"}, status=400)

    employees = list(empolyee_collection.find(
        {"skills": skill},
        {"_id": 0}
    ))
    return JsonResponse(employees, safe=False)
