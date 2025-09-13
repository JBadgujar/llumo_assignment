from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

urlpatterns = [
    path("employees/by-department", csrf_exempt(views.list_employees_by_department), name="list_employees_by_department"),
    path("employees/avg-salary", csrf_exempt(views.avg_salary_by_department), name="avg_salary_by_department"),
    path("employees/search", csrf_exempt(views.search_employees_by_skill), name="search_employees_by_skill"),

    path("employees", csrf_exempt(views.create_employee), name="create_employee"),
    path("employees/<str:employee_id>", csrf_exempt(views.get_employee), name="get_employee"),
    path("employees/<str:employee_id>/update", csrf_exempt(views.update_employee), name="update_employee"),
    path("employees/<str:employee_id>/delete", csrf_exempt(views.delete_employee), name="delete_employee"),
]