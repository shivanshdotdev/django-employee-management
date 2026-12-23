from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Department
from django.db.models import Q

# Create your views here.

def dashboard(request):
    search_query = request.GET.get("search","").strip()

    departments = Department.objects.all()
    if search_query:
        departments = departments.filter(
            Q(name__icontains = search_query) | 
            Q(location__icontains = search_query) |
            Q(dept_id__icontains = search_query)
        )
    return render(request, "departments/dashboard.html",{"departments" : departments,"search_query": search_query})

def add_departments(request):
    total = Department.objects.last().dept_id
    return render(request, "departments/add_departments.html", {"key" : total+1})

def insert_departments(request):
    
    dept_id = request.POST.get("dept_id")
    name = request.POST.get("name")
    location = request.POST.get("location")

    if Department.objects.filter(dept_id = dept_id).exists():
        messages.error(request, "This dept_Id already exixts!")

        return redirect("dashboard")

    else:

        Department.objects.create(
            dept_id = dept_id,
            name = name,
            location = location
        )
        return redirect("dashboard")

def delete_department(request, dept_id):
    if request.method == "POST":
        dept = Department.objects.get(dept_id = dept_id)
        dept.delete()
        messages.success(request, "Department deleted!?")

        return redirect("dashboard")

def update_department(request, dept_id):
    dept = get_object_or_404(Department, dept_id = dept_id)

    if request.method == "POST":

        dept.name = request.POST.get("name")
        dept.location = request.POST.get("location")

        dept.save()

        messages.success(request, "Department updated!")

        return redirect("dashboard")
    return render(request, "departments/update_dept.html", {
            "dept": dept
        })

    

# Create your views here.
