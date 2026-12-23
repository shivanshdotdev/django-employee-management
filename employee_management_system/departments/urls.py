from django.urls import path 
from . import views

urlpatterns = [
        path("add_departments/", views.add_departments, name="add_departments"),
        path("insert_departments/", views.insert_departments, name="insert_departments"),
        path("", views.dashboard, name = "dashboard"),
        path("delete_department/<int:dept_id>/", views.delete_department, name = "delete_department"),
        path("update_department/<int:dept_id>/", views.update_department, name = "update_department"),
        
]
